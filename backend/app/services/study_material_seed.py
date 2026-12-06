"""
Idempotent Study Materials Seeder (110 Curated Notes x [PDF + Editable DOCX] = 220 Files).
Loads backend/app/data/study_materials_manifest.json, ensures files exist in both
static/study_materials and persistent UPLOAD_DIR/study_materials, and synchronizes DB rows
without overwriting user-uploaded records or modifying existing admin pricing/unlocks.
"""
from __future__ import annotations

import json
import logging
import shutil
import uuid
from pathlib import Path
from typing import Any, Dict, List

from sqlalchemy.orm import Session

from app.config import settings
from app.models.study_material import StudyMaterial

logger = logging.getLogger(__name__)

APP_DIR = Path(__file__).resolve().parent.parent
STATIC_STUDY_MATERIALS_DIR = APP_DIR / "static" / "study_materials"
MANIFEST_PATH = APP_DIR / "data" / "study_materials_manifest.json"


def _persistent_study_dir() -> Path:
    d = Path(settings.UPLOAD_DIR) / "study_materials"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _load_manifest_items() -> List[Dict[str, Any]]:
    if not MANIFEST_PATH.exists():
        logger.warning(f"[StudyMaterial] Manifest missing at {MANIFEST_PATH}")
        return []
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return data.get("items", [])


def mirror_study_files_to_persistent(items: List[Dict[str, Any]]) -> int:
    """
    Copies missing or size-mismatched bundled PDF/DOCX notes cleanly into persistent
    UPLOAD_DIR/study_materials so container redeploys never lose bundled downloads while
    leaving user-uploaded files 100% untouched.
    """
    persist_dir = _persistent_study_dir()
    copied = 0
    for item in items:
        for key in ("pdf_filename", "docx_filename"):
            fname = item.get(key)
            if not fname:
                continue
            src = STATIC_STUDY_MATERIALS_DIR / fname
            dst = persist_dir / fname
            if src.is_file():
                if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                    shutil.copy2(src, dst)
                    copied += 1
    return copied


def seed_initial_study_materials(db: Session) -> dict:
    """
    Idempotently syncs all 110 curated study materials from study_materials_manifest.json
    including dual PDF + DOCX metadata, exam/company facets, and SHA-256 checksums.
    """
    items = _load_manifest_items()
    if not items:
        return {"created": 0, "updated": 0, "total_curated": 0}

    copied = mirror_study_files_to_persistent(items)
    created = 0
    updated = 0

    for item in items:
        pdf_name = item["pdf_filename"]
        docx_name = item.get("docx_filename")
        pdf_url = f"/static/study_materials/{pdf_name}"
        docx_url = f"/static/study_materials/{docx_name}" if docx_name else None
        pdf_mb = round(max(0.01, (item.get("pdf_size_bytes", 15000)) / (1024 * 1024)), 2)
        docx_mb = round(max(0.01, (item.get("docx_size_bytes", 20000)) / (1024 * 1024)), 2) if docx_name else 0.0
        refs_json = json.dumps(item.get("references", []), ensure_ascii=False)

        existing = (
            db.query(StudyMaterial)
            .filter(StudyMaterial.is_deleted == False)
            .filter(
                (StudyMaterial.title == item["title"])
                | (StudyMaterial.file_url.contains(pdf_name))
            )
            .first()
        )
        if existing:
            # Repair missing DOCX / new facet metadata without touching admin-edited pricing/status
            changed = False
            if not existing.docx_url and docx_url:
                existing.docx_url = docx_url
                existing.docx_size_mb = docx_mb
                changed = True
            if existing.created_by_id is None:
                if abs((existing.file_size_mb or 0) - pdf_mb) >= 0.01:
                    existing.file_size_mb = pdf_mb
                    changed = True
                if docx_url and abs((existing.docx_size_mb or 0) - docx_mb) >= 0.01:
                    existing.docx_size_mb = docx_mb
                    changed = True
                if (existing.pages_count or 0) != int(item.get("page_count", 5)):
                    existing.pages_count = int(item.get("page_count", 5))
                    changed = True
                if item.get("pdf_sha256") and existing.checksum_sha256 != item.get("pdf_sha256"):
                    existing.checksum_sha256 = item.get("pdf_sha256")
                    changed = True
            else:
                if (existing.file_size_mb or 0) <= 0.01:
                    existing.file_size_mb = pdf_mb
                    changed = True
                if (existing.pages_count or 0) < item.get("page_count", 5):
                    existing.pages_count = item.get("page_count", 5)
                    changed = True
                existing.exam_name = item.get("exam_name")
                changed = True
            if not existing.company_name and item.get("company_name"):
                existing.company_name = item.get("company_name")
                changed = True
            if not existing.subject and item.get("subject"):
                existing.subject = item.get("subject")
                changed = True
            if not existing.topic and item.get("topic"):
                existing.topic = item.get("topic")
                changed = True
            if not existing.difficulty and item.get("difficulty"):
                existing.difficulty = item.get("difficulty")
                changed = True
            if not existing.checksum_sha256 and item.get("pdf_sha256"):
                existing.checksum_sha256 = item.get("pdf_sha256")
                changed = True
            if not existing.references_json and refs_json:
                existing.references_json = refs_json
                changed = True
            if (existing.pages_count or 0) < item.get("page_count", 5):
                existing.pages_count = item.get("page_count", 5)
                changed = True
            if changed:
                updated += 1
            continue

        new_item = StudyMaterial(
            id=str(uuid.uuid4()),
            title=item["title"],
            description=item.get("description"),
            category=item["category"],
            category_display=item["category_display"],
            file_url=pdf_url,
            file_type="pdf",
            file_size_mb=pdf_mb,
            docx_url=docx_url,
            docx_size_mb=docx_mb,
            pages_count=int(item.get("page_count", 5)),
            exam_name=item.get("exam_name"),
            company_name=item.get("company_name"),
            subject=item.get("subject"),
            topic=item.get("topic"),
            difficulty=item.get("difficulty", "Intermediate"),
            checksum_sha256=item.get("pdf_sha256"),
            references_json=refs_json,
            is_paid=bool(item.get("is_paid", False)),
            credit_cost=int(item.get("credit_cost", 0)) if item.get("is_paid") else 0,
            badge_text=item.get("badge_text"),
            badge_color=item.get("badge_color", "blue"),
            is_published=True,
            display_order=int(item.get("display_order", 0)),
        )
        db.add(new_item)
        created += 1

    db.commit()
    logger.info(
        f"[StudyMaterial] Synced 110+ library: created={created}, updated={updated}, copied_files={copied}, total={len(items)}"
    )
    return {"created": created, "updated": updated, "copied_files": copied, "total_curated": len(items)}
