"""Offline resumable generator & validator for Testora Quiz 110+ Study Notes (PDF + DOCX)."""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT_BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_BACKEND))

from app.data.study_modules import get_all_study_notes
from app.services.doc_renderer import generate_and_validate_note_files

OUT_DIR = ROOT_BACKEND / "app" / "static" / "study_materials"
MANIFEST_PATH = ROOT_BACKEND / "app" / "data" / "study_materials_manifest.json"


def main():
    notes = get_all_study_notes()
    print(f"Loaded {len(notes)} unique curated study notes.")
    manifest_items = []
    cat_counts = Counter()
    total_pdf_bytes = 0
    total_docx_bytes = 0
    min_pages = 999

    for idx, spec in enumerate(notes, start=1):
        meta = generate_and_validate_note_files(spec, OUT_DIR)
        manifest_items.append(meta)
        cat_counts[meta["category"]] += 1
        total_pdf_bytes += meta["pdf_size_bytes"]
        total_docx_bytes += meta["docx_size_bytes"]
        min_pages = min(min_pages, meta["page_count"])
        if idx % 20 == 0 or idx == len(notes):
            print(f"  Generated [{idx}/{len(notes)}] -> last: {meta['slug']} ({meta['page_count']} pages)")

    manifest = {
        "total_notes": len(manifest_items),
        "total_pdf_files": len(manifest_items),
        "total_docx_files": len(manifest_items),
        "total_pdf_mb": round(total_pdf_bytes / (1024 * 1024), 2),
        "total_docx_mb": round(total_docx_bytes / (1024 * 1024), 2),
        "min_page_count": min_pages,
        "category_counts": dict(cat_counts),
        "items": manifest_items,
    }
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print("SUCCESS Summary:", json.dumps({k: v for k, v in manifest.items() if k != "items"}, indent=2))


if __name__ == "__main__":
    main()
