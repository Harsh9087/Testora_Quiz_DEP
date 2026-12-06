"""
Idempotent Question Bank Sets Seeder (50 Sets x 50 Verified Qs = 2,500+ Public Practice Questions).
Reads backend/app/data/question_bank_sets_data.json, mirrors 50 PDF + 50 DOCX files to
persistent UPLOAD_DIR/question_banks, and seeds QuestionBankSet + Question records safely.
Strictly isolates curated sets (is_public_practice=True, exam_id=None, workspace_id=None)
from private Teacher Knowledge Base and unpublished examination questions.
"""
from __future__ import annotations

import json
import logging
import shutil
import uuid
from pathlib import Path
from typing import Any, Dict

from sqlalchemy.orm import Session

from app.config import settings
from app.models.institution import get_or_create_subject
from app.models.question import Question, QuestionBankSet

logger = logging.getLogger(__name__)

APP_DIR = Path(__file__).resolve().parent.parent
STATIC_QB_DIR = APP_DIR / "static" / "question_banks"
DATA_PATH = APP_DIR / "data" / "question_bank_sets_data.json"


def _persistent_qb_dir() -> Path:
    d = Path(settings.UPLOAD_DIR) / "question_banks"
    d.mkdir(parents=True, exist_ok=True)
    return d


def mirror_qb_files_to_persistent(sets: list) -> int:
    persist_dir = _persistent_qb_dir()
    copied = 0
    for s in sets:
        for key in ("pdf_filename", "docx_filename"):
            fname = s.get(key)
            if not fname:
                continue
            src = STATIC_QB_DIR / fname
            dst = persist_dir / fname
            if src.is_file():
                if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                    shutil.copy2(src, dst)
                    copied += 1
    return copied


def seed_question_bank_sets(db: Session) -> Dict[str, Any]:
    """
    Idempotently seeds all 50 verified QuestionBankSet containers and their 2,500+
    linked Question records. Leaves private teacher KB and exam questions untouched.
    """
    if not DATA_PATH.exists():
        logger.warning(f"[QB Sets] Data file missing at {DATA_PATH}")
        return {"sets_created": 0, "questions_created": 0, "total_sets": 0}

    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    sets = payload.get("sets", [])
    if not sets:
        return {"sets_created": 0, "questions_created": 0, "total_sets": 0}

    copied = mirror_qb_files_to_persistent(sets)
    subject_cache: Dict[str, str] = {}
    sets_created = 0
    questions_created = 0

    for s_spec in sets:
        slug = s_spec["slug"]
        pdf_url = f"/static/question_banks/{s_spec['pdf_filename']}"
        docx_url = f"/static/question_banks/{s_spec['docx_filename']}"
        pdf_mb = round(max(0.01, (s_spec.get("pdf_size_bytes", 30000)) / (1024 * 1024)), 2)
        docx_mb = round(max(0.01, (s_spec.get("docx_size_bytes", 35000)) / (1024 * 1024)), 2)
        refs_json = json.dumps(s_spec.get("references", []), ensure_ascii=False)

        qb_set = (
            db.query(QuestionBankSet)
            .filter(QuestionBankSet.slug == slug, QuestionBankSet.is_deleted == False)
            .first()
        )
        if not qb_set:
            qb_set = QuestionBankSet(
                id=str(uuid.uuid4()),
                slug=slug,
                title=s_spec["title"],
                description=s_spec.get("description"),
                category=s_spec["category"],
                category_display=s_spec["category_display"],
                subcategory=s_spec.get("subcategory"),
                exam_name=s_spec.get("exam_name"),
                company_name=s_spec.get("company_name"),
                subject=s_spec.get("subject"),
                topic=s_spec.get("topic"),
                difficulty=s_spec.get("difficulty", "Mixed"),
                total_questions=len(s_spec.get("questions", [])),
                pdf_url=pdf_url,
                pdf_size_mb=pdf_mb,
                docx_url=docx_url,
                docx_size_mb=docx_mb,
                pages_count=int(s_spec.get("pages_count", 10)),
                checksum_sha256=s_spec.get("pdf_sha256"),
                references_json=refs_json,
                is_published=True,
                is_public_practice=True,
                display_order=int(s_spec.get("display_order", 0)),
            )
            db.add(qb_set)
            db.flush()
            sets_created += 1

        # Count existing questions attached to this set — skip full scan if already complete!
        existing_count = (
            db.query(Question.id)
            .filter(Question.question_bank_set_id == qb_set.id, Question.is_deleted == False)
            .count()
        )
        target_qs = s_spec.get("questions", [])
        if existing_count >= len(target_qs):
            if qb_set.total_questions != existing_count:
                qb_set.total_questions = existing_count
            continue

        existing_prompts = {
            row[0]
            for row in db.query(Question.question_text)
            .filter(Question.question_bank_set_id == qb_set.id, Question.is_deleted == False)
            .all()
        }

        subj_name = s_spec.get("subject") or s_spec["category_display"]
        if subj_name not in subject_cache:
            subj_obj = get_or_create_subject(db, subj_name)
            subject_cache[subj_name] = subj_obj.id
        subject_id = subject_cache[subj_name]

        for q_item in target_qs:
            q_text = q_item["question_text"].strip()
            if q_text in existing_prompts:
                continue
            existing_prompts.add(q_text)
            q_row = Question(
                id=str(uuid.uuid4()),
                subject_id=subject_id,
                question_bank_set_id=qb_set.id,
                question_type="MCQ",
                question_text=q_text,
                options_json=json.dumps(q_item["options"], ensure_ascii=False),
                correct_answer=q_item["correct_answer"],
                explanation=q_item["explanation"],
                formula=q_item.get("formula"),
                reference_text=q_item.get("reference"),
                difficulty=str(q_item.get("difficulty", "medium")).lower(),
                bloom_level="applying",
                estimated_time_seconds=60,
                topic=q_item.get("topic") or s_spec.get("topic"),
                subtopic=s_spec.get("subcategory"),
                category=s_spec["category_display"],
                exam_name=s_spec.get("exam_name"),
                company_name=s_spec.get("company_name"),
                is_approved=True,
                is_bank_question=True,
                is_public_practice=True,
                workspace_id=None,
                created_by=None,
                exam_id=None,
                tags=f"{s_spec['category']},{slug}",
            )
            db.add(q_row)
            questions_created += 1

    db.commit()
    logger.info(
        f"[QB Sets] Synced 50 sets: sets_created={sets_created}, questions_created={questions_created}, copied_files={copied}"
    )
    return {
        "sets_created": sets_created,
        "questions_created": questions_created,
        "copied_files": copied,
        "total_sets": len(sets),
    }
