"""
Offline generator & global validator for Testora Quiz 50 Question Bank Sets (2,500+ Verified Questions).
Outputs:
  - backend/app/static/question_banks/<slug>.pdf & <slug>.docx (100 files total)
  - backend/app/data/question_bank_manifest.json
  - backend/app/data/question_bank_sets_data.json (clean seed source)
  - backend/app/data/question_bank_validation_report.json
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT_BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_BACKEND))

from app.data.qb_modules import get_all_question_bank_sets
from app.data.qb_modules.verifiers import normalize_prompt_key
from app.services.doc_renderer import generate_and_validate_qb_set_files

OUT_DIR = ROOT_BACKEND / "app" / "static" / "question_banks"
MANIFEST_PATH = ROOT_BACKEND / "app" / "data" / "question_bank_manifest.json"
DATA_PATH = ROOT_BACKEND / "app" / "data" / "question_bank_sets_data.json"
REPORT_PATH = ROOT_BACKEND / "app" / "data" / "question_bank_validation_report.json"


def main() -> None:
    sets = get_all_question_bank_sets()
    print(f"Loaded {len(sets)} Question Bank sets for global validation & PDF/DOCX rendering.")

    seen_prompts: dict[str, str] = {}
    seen_slugs: set[str] = set()
    duplicates: list[dict] = []
    errors: list[str] = []
    method_counts = Counter()
    cat_set_counts = Counter()
    cat_q_counts = Counter()
    manifest_items = []
    seed_sets = []
    total_pdf_bytes = 0
    total_docx_bytes = 0
    min_pages = 999
    total_questions = 0

    for idx, set_spec in enumerate(sets, start=1):
        slug = set_spec["slug"]
        if slug in seen_slugs:
            errors.append(f"Duplicate set slug: {slug}")
        seen_slugs.add(slug)

        qs = set_spec["questions"]
        if len(qs) < 50:
            errors.append(f"Set {slug} has only {len(qs)} questions (minimum 50 required).")

        for q_i, q in enumerate(qs, start=1):
            prompt = str(q.get("question_text", "")).strip()
            opts = [str(o).strip() for o in q.get("options", [])]
            ans = str(q.get("correct_answer", "")).strip()
            exp = str(q.get("explanation", "")).strip()
            if not prompt:
                errors.append(f"{slug} Q{q_i}: empty prompt")
            if len(opts) != 4 or len(set(opts)) != 4 or any(not o for o in opts):
                errors.append(f"{slug} Q{q_i}: options invalid ({opts})")
            if ans not in opts:
                errors.append(f"{slug} Q{q_i}: correct_answer '{ans}' not in options {opts}")
            if len(exp) < 5:
                errors.append(f"{slug} Q{q_i}: empty/short explanation")

            key = normalize_prompt_key(prompt)
            if key in seen_prompts:
                duplicates.append({
                    "key": key[:80],
                    "first": seen_prompts[key],
                    "duplicate": f"{slug} Q{q_i}",
                })
            else:
                seen_prompts[key] = f"{slug} Q{q_i}"

            method_counts[q.get("verification_method", "curated")] += 1

        meta = generate_and_validate_qb_set_files(set_spec, qs, OUT_DIR)
        manifest_items.append(meta)
        seed_entry = {**meta, "questions": qs}
        seed_sets.append(seed_entry)

        cat = meta["category_display"]
        cat_set_counts[cat] += 1
        cat_q_counts[cat] += len(qs)
        total_questions += len(qs)
        total_pdf_bytes += meta["pdf_size_bytes"]
        total_docx_bytes += meta["docx_size_bytes"]
        min_pages = min(min_pages, meta["pages_count"])
        if idx % 10 == 0 or idx == len(sets):
            print(f"  Generated [{idx}/{len(sets)}] -> {slug} ({meta['pages_count']} pages, {len(qs)} Qs)")

    if duplicates or errors:
        print(f"VALIDATION ISSUES FOUND: {len(errors)} errors, {len(duplicates)} duplicates.")
        for e in errors[:20]:
            print("  ERROR:", e)
        for d in duplicates[:20]:
            print("  DUP:", d)
        if errors or duplicates:
            sys.exit(1)

    report = {
        "total_sets": len(manifest_items),
        "total_questions": total_questions,
        "unique_normalized_prompts": len(seen_prompts),
        "duplicate_count": len(duplicates),
        "error_count": len(errors),
        "total_pdf_files": len(manifest_items),
        "total_docx_files": len(manifest_items),
        "total_pdf_mb": round(total_pdf_bytes / (1024 * 1024), 2),
        "total_docx_mb": round(total_docx_bytes / (1024 * 1024), 2),
        "min_pages_per_pdf": min_pages,
        "verification_methods": dict(method_counts),
        "category_sets": dict(cat_set_counts),
        "category_questions": dict(cat_q_counts),
    }

    MANIFEST_PATH.write_text(json.dumps({**report, "items": manifest_items}, indent=2, ensure_ascii=False), encoding="utf-8")
    DATA_PATH.write_text(json.dumps({"sets": seed_sets}, indent=2, ensure_ascii=False), encoding="utf-8")
    REPORT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print("SUCCESS Question Bank Report:", json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
