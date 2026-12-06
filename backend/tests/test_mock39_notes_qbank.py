import json
import os
from collections import defaultdict
from pathlib import Path

import pytest
from pypdf import PdfReader

from app.config import settings
from app.models.document import Document
from app.models.exam import Exam
from app.models.institution import Institution, Subject
from app.models.mock_test import MockTest, MockTestPurchase
from app.models.question import Question
from app.models.study_material import StudyMaterial
from app.models.user import User
from app.utils.timezone import now_utc
from app.services.mock_test_seed import (
    seed_initial_mock_tests,
    sync_approved_placement_mock_tests,
)
from app.services.question_bank_seed import seed_curated_question_bank
from app.services.question_bank_set_seed import seed_question_bank_sets
from app.services.study_material_seed import (
    MANIFEST_PATH as STUDY_MANIFEST_PATH,
    seed_initial_study_materials,
)
from app.models.question import QuestionBankSet
from app.services.workspace_service import bootstrap_personal_workspace
from app.utils.security import get_password_hash
from tests.conftest import TestingSessionLocal


EXPECTED_DISTRIBUTION = {
    "accenture": (7, 200),
    "capgemini": (7, 200),
    "cognizant": (7, 200),
    "infosys": (6, 168),
    "tcs": (6, 176),
    "wipro": (6, 170),
}


def _create_user_and_login(db, email: str, role: str, full_name: str):
    inst = db.query(Institution).first()
    user = User(
        email=email,
        hashed_password=get_password_hash("securepassword"),
        full_name=full_name,
        role=role,
        institution_id=inst.id if inst else None,
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    if role in ("teacher", "inst_admin", "super_admin"):
        bootstrap_personal_workspace(user, db)
    return user


# =============================================================================
# 1. 39 APPROVED MOCK TESTS & VISIBILITY TESTS
# =============================================================================


@pytest.mark.anyio
async def test_approved_39_mock_tests_seed_distribution_and_idempotency(
    client, teacher_auth, student_auth
):
    db = TestingSessionLocal()
    try:
        _create_user_and_login(
            db, "superadmin39@aegeus.edu", "super_admin", "Super Admin"
        )
        # First seed
        seed_initial_mock_tests(db)
        first_res = sync_approved_placement_mock_tests(db)
        assert first_res["skipped_invalid"] == 0

        # Second seed must be strictly idempotent
        second_res = sync_approved_placement_mock_tests(db)
        assert second_res["created"] == 0
        assert second_res["updated"] == 0

        # Verify exact approved distribution against data file
        data_file = (
            Path(__file__).resolve().parents[1]
            / "app"
            / "data"
            / "approved_mock_tests.json"
        )
        raw_packages = json.loads(data_file.read_text(encoding="utf-8"))
        assert len(raw_packages) == 39
        approved_titles = {pkg["title"] for pkg in raw_packages}

        seeded_approved = (
            db.query(MockTest)
            .filter(MockTest.title.in_(approved_titles), MockTest.is_deleted == False)
            .all()
        )
        assert len(seeded_approved) == 39

        by_company = defaultdict(lambda: [0, 0])
        for mt in seeded_approved:
            assert mt.status == "published"
            assert mt.visibility_target == "all"
            assert mt.is_free is True
            qs = json.loads(mt.questions_json or "[]")
            assert len(qs) > 0
            for q in qs:
                assert q.get("correct_answer")
                assert q.get("explanation")
            by_company[mt.company_slug][0] += 1
            by_company[mt.company_slug][1] += len(qs)

        total_tests = sum(v[0] for v in by_company.values())
        total_qs = sum(v[1] for v in by_company.values())
        assert total_tests == 39
        assert total_qs == 1114
        for slug, (exp_t, exp_q) in EXPECTED_DISTRIBUTION.items():
            assert tuple(by_company[slug]) == (exp_t, exp_q)

        # Verify total library preserves legacy corporate (6) + academic (5) + approved (39) = 50
        all_published = (
            db.query(MockTest)
            .filter(MockTest.status == "published", MockTest.is_deleted == False)
            .all()
        )
        assert len(all_published) >= 50
    finally:
        db.close()

    # Check API visibility for Student, Teacher, and Companies endpoint
    s_res = await client.get("/api/v1/mock-tests", headers=student_auth)
    assert s_res.status_code == 200
    s_list = s_res.json()
    assert len(s_list) >= 50

    t_res = await client.get("/api/v1/mock-tests/teacher-library", headers=teacher_auth)
    assert t_res.status_code == 200
    t_list = t_res.json()
    assert len(t_list) >= 50

    c_res = await client.get("/api/v1/mock-tests/companies", headers=student_auth)
    assert c_res.status_code == 200
    comp_map = {c["slug"]: c["count"] for c in c_res.json()}
    for slug in EXPECTED_DISTRIBUTION:
        assert comp_map.get(slug, 0) >= EXPECTED_DISTRIBUTION[slug][0]


@pytest.mark.anyio
async def test_mock_test_attempt_and_security_and_purchase_preservation(
    client, student_auth
):
    db = TestingSessionLocal()
    try:
        _create_user_and_login(
            db, "superadmin_mt@aegeus.edu", "super_admin", "Admin User"
        )
        seed_initial_mock_tests(db)
        student = db.query(User).filter(User.email == "student@aegeus.edu").first()

        # Find one legacy paid test and record an existing purchase
        paid_legacy = (
            db.query(MockTest)
            .filter(MockTest.is_free == False, MockTest.credit_cost > 0)
            .first()
        )
        assert paid_legacy is not None
        purchase = MockTestPurchase(
            student_id=student.id,
            mock_test_id=paid_legacy.id,
            amount_paid_inr=0,
            amount_paid_paise=0,
            payment_method="CREDITS",
            status="unlocked",
        )
        db.add(purchase)
        db.commit()

        # Pick an approved free test from Accenture
        acc_test = (
            db.query(MockTest)
            .filter(MockTest.company_slug == "accenture", MockTest.is_free == True)
            .first()
        )
        assert acc_test is not None
        acc_id = acc_test.id
        paid_id = paid_legacy.id

        # Re-run seed to confirm purchases and paid pricing are preserved
        seed_initial_mock_tests(db)
        db.refresh(paid_legacy)
        assert paid_legacy.is_free is False
        assert paid_legacy.credit_cost > 0
        kept = (
            db.query(MockTestPurchase)
            .filter(
                MockTestPurchase.mock_test_id == paid_id,
                MockTestPurchase.student_id == student.id,
            )
            .first()
        )
        assert kept is not None and kept.status == "unlocked"
    finally:
        db.close()

    # Admin login
    admin_login = await client.post(
        "/api/v1/auth/login",
        json={"email": "superadmin_mt@aegeus.edu", "password": "securepassword"},
    )
    assert admin_login.status_code == 200
    admin_auth = {"Authorization": f"Bearer {admin_login.json()['access_token']}"}

    # Student detail strips correct answers
    st_det = await client.get(f"/api/v1/mock-tests/{acc_id}", headers=student_auth)
    assert st_det.status_code == 200
    st_qs = st_det.json()["questions"]
    assert len(st_qs) > 0
    for q in st_qs:
        assert "correct_answer" not in q

    # Admin detail preserves correct answers
    ad_det = await client.get(f"/api/v1/mock-tests/admin/{acc_id}", headers=admin_auth)
    assert ad_det.status_code == 200
    ad_qs = ad_det.json()["questions"]
    assert ad_qs[0].get("correct_answer")

    # Start free, submit answers, verify solution review
    unlock_res = await client.post(
        f"/api/v1/mock-tests/{acc_id}/start-free", headers=student_auth
    )
    assert unlock_res.status_code == 200

    first_q = ad_qs[0]
    submit_res = await client.post(
        f"/api/v1/mock-tests/{acc_id}/submit",
        headers=student_auth,
        json={"answers": {first_q["id"]: first_q["correct_answer"]}},
    )
    assert submit_res.status_code == 200
    s_data = submit_res.json()
    assert s_data["correct_count"] == 1

    review_res = await client.get(
        f"/api/v1/mock-tests/{acc_id}/solution-review", headers=student_auth
    )
    assert review_res.status_code == 200
    assert review_res.json()["correct_count"] == 1


# =============================================================================
# 2. STUDY NOTES & PERSISTENT PDF STORAGE TESTS
# =============================================================================


@pytest.mark.anyio
async def test_study_materials_real_pdfs_reader_download_and_permissions(
    client, teacher_auth, student_auth, tmp_path, monkeypatch
):
    upload_root = tmp_path / "persistent_uploads"
    upload_root.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(settings, "UPLOAD_DIR", str(upload_root))

    db = TestingSessionLocal()
    try:
        teacher_b = _create_user_and_login(
            db, "teacher_b@aegeus.edu", "teacher", "Teacher B"
        )
        assert teacher_b.id is not None

        manifest_data = json.loads(STUDY_MANIFEST_PATH.read_text(encoding="utf-8"))
        curated_items = manifest_data["items"]
        assert len(curated_items) >= 110

        res1 = seed_initial_study_materials(db)
        assert res1["created"] == len(curated_items)

        # Idempotent re-run
        res2 = seed_initial_study_materials(db)
        assert res2["created"] == 0
        assert res2["total_curated"] == len(curated_items)

        # Confirm every seeded PDF & Word DOCX exists and is valid
        static_dir = (
            Path(__file__).resolve().parents[1]
            / "app"
            / "static"
            / "study_materials"
        )
        mats = db.query(StudyMaterial).filter(StudyMaterial.is_deleted == False).all()
        assert len(mats) >= 110
        free_mat = next((m for m in mats if not m.is_paid and m.category == "quantitative_aptitude"), None)
        paid_mat = next((m for m in mats if m.is_paid and m.credit_cost > 0), None)
        assert free_mat is not None
        assert paid_mat is not None
        free_id = free_mat.id
        paid_id = paid_mat.id

        for note in curated_items[:15]:
            pdf_path = static_dir / note["pdf_filename"]
            docx_path = static_dir / note["docx_filename"]
            assert pdf_path.exists(), f"Missing PDF: {pdf_path}"
            assert docx_path.exists(), f"Missing DOCX: {docx_path}"
            assert pdf_path.stat().st_size > 4000
            assert docx_path.stat().st_size > 4000
            reader = PdfReader(str(pdf_path))
            assert len(reader.pages) >= 5
    finally:
        db.close()

    # Catalog pagination & categories check
    cat_res = await client.get("/api/v1/study-materials/categories", headers=student_auth)
    assert cat_res.status_code == 200
    cat_slugs = {c["slug"] for c in cat_res.json()}
    for required in (
        "quantitative_aptitude",
        "logical_reasoning",
        "verbal_ability",
        "programming_coding",
        "cs_it_subjects",
        "company_placement",
        "cat_mba",
        "gate_prep",
        "jee_prep",
        "neet_ug",
        "ugc_net",
        "govt_exams",
        "interview_career",
    ):
        assert required in cat_slugs

    catalog_res = await client.get("/api/v1/study-materials/catalog?page=1&limit=18", headers=student_auth)
    assert catalog_res.status_code == 200
    assert catalog_res.json()["total"] >= 110
    assert len(catalog_res.json()["items"]) == 18

    # Student can stream & read free study note (PDF + Word DOCX) and toggle bookmark
    file_res = await client.get(
        f"/api/v1/study-materials/{free_id}/file?format=pdf", headers=student_auth
    )
    assert file_res.status_code == 200
    assert file_res.content[:5] == b"%PDF-"

    docx_res = await client.get(
        f"/api/v1/study-materials/{free_id}/file?format=docx&download=1", headers=student_auth
    )
    assert docx_res.status_code == 200
    assert docx_res.content[:4] == b"PK\x03\x04"

    bm_res = await client.post(f"/api/v1/study-materials/{free_id}/bookmark", headers=student_auth)
    assert bm_res.status_code == 200
    assert bm_res.json()["is_bookmarked"] is True

    reader_res = await client.get(
        f"/api/v1/study-materials/{free_id}/reader", headers=student_auth
    )
    assert reader_res.status_code == 200
    assert reader_res.json()["total_pages"] >= 5

    # Locked paid note is blocked for student (403) but readable by Teacher
    locked_res = await client.get(
        f"/api/v1/study-materials/{paid_id}/file", headers=student_auth
    )
    assert locked_res.status_code == 403
    teacher_paid_res = await client.get(
        f"/api/v1/study-materials/{paid_id}/file", headers=teacher_auth
    )
    assert teacher_paid_res.status_code == 200

    # Upload validation: reject spoofed executable/text disguised as .pdf
    bad_upload = await client.post(
        "/api/v1/study-materials/upload-file",
        headers=teacher_auth,
        files={"file": ("fake.pdf", b"NOT A REAL PDF FILE", "application/pdf")},
    )
    assert bad_upload.status_code == 400

    # Valid teacher PDF upload saves inside persistent UPLOAD_DIR/study_materials
    sample_pdf_bytes = file_res.content
    good_upload = await client.post(
        "/api/v1/study-materials/upload-file",
        headers=teacher_auth,
        files={"file": ("custom_note.pdf", sample_pdf_bytes, "application/pdf")},
    )
    assert good_upload.status_code == 200
    file_url = good_upload.json()["file_url"]
    assert file_url.startswith("/static/study_materials/")

    saved_files = list((upload_root / "study_materials").glob("custom_note_*.pdf"))
    assert len(saved_files) == 1

    # Teacher creates note record pointing to uploaded persistent file
    create_res = await client.post(
        "/api/v1/study-materials/",
        headers=teacher_auth,
        json={
            "title": "Teacher Uploaded Graph Notes",
            "description": "Original teacher revision PDF for BFS/DFS.",
            "category": "dsa",
            "file_url": file_url,
            "file_type": "pdf",
            "credit_cost": 0,
            "is_paid": False,
        },
    )
    assert create_res.status_code == 201
    created_id = create_res.json()["item"]["id"]

    # Teacher B cannot delete or edit Teacher A's or seeded Admin materials
    login_b = await client.post(
        "/api/v1/auth/login",
        json={"email": "teacher_b@aegeus.edu", "password": "securepassword"},
    )
    teacher_b_auth = {"Authorization": f"Bearer {login_b.json()['access_token']}"}
    assert (
        await client.delete(
            f"/api/v1/study-materials/{created_id}", headers=teacher_b_auth
        )
    ).status_code == 403
    assert (
        await client.delete(
            f"/api/v1/study-materials/{free_id}", headers=teacher_auth
        )
    ).status_code == 403

    # Owner Teacher A can delete their own uploaded material
    assert (
        await client.delete(
            f"/api/v1/study-materials/{created_id}", headers=teacher_auth
        )
    ).status_code == 200


# =============================================================================
# 3. QUESTION BANK & STRICT WORKSPACE / EXAM SECURITY ISOLATION TESTS
# =============================================================================


@pytest.mark.anyio
async def test_question_bank_security_isolation_and_practice_flow(
    client, teacher_auth, student_auth
):
    db = TestingSessionLocal()
    try:
        res1 = seed_curated_question_bank(db)
        assert res1["created"] >= 20
        res2 = seed_curated_question_bank(db)
        assert res2["created"] == 0

        # Seed all 50 complete Question Bank Sets (2,500+ Qs) and confirm idempotency
        qb1 = seed_question_bank_sets(db)
        assert qb1["sets_created"] == 50
        assert qb1["questions_created"] == 2500
        qb2 = seed_question_bank_sets(db)
        assert qb2["sets_created"] == 0
        assert qb2["questions_created"] == 0

        # Seed a separate Teacher B + private bank question + unpublished exam question
        teacher_b = _create_user_and_login(
            db, "teacher_sec_b@aegeus.edu", "teacher", "Teacher Sec B"
        )
        inst = db.query(Institution).first()
        subj = db.query(Subject).first()

        private_doc = Document(
            title="Private Confidential Syllabus.pdf",
            filename="private.pdf",
            file_path="/tmp/private.pdf",
            file_hash="hash_private_b",
            uploader_id=teacher_b.id,
            workspace_id=None,
            subject_id=subj.id,
        )
        db.add(private_doc)
        db.commit()
        db.refresh(private_doc)

        # Private question belonging only to Teacher B
        q_private_b = Question(
            question_text="SECRET_TEACHER_B_QUESTION: Confidential formula?",
            question_type="mcq",
            options_json=json.dumps(["A", "B", "C", "D"]),
            correct_answer="A",
            difficulty="hard",
            topic="Secret Topic",
            category="technical_subjects",
            created_by=teacher_b.id,
            is_approved=True,
            is_bank_question=True,
            is_public_practice=False,
        )
        # Confidential unpublished exam question (exam_id != None)
        exam = Exam(
            name="Midterm Confidential Exam",
            subject_id=subj.id,
            duration_minutes=60,
            total_marks=10,
            passing_marks=4,
            start_time=now_utc(),
            end_time=now_utc(),
            exam_code="CONF2026",
            created_by=teacher_b.id,
            is_published=False,
        )
        db.add(exam)
        db.commit()
        db.refresh(exam)

        q_exam_secret = Question(
            question_text="CONFIDENTIAL_EXAM_QUESTION: Leak check?",
            question_type="mcq",
            options_json=json.dumps(["X", "Y", "Z", "W"]),
            correct_answer="X",
            difficulty="hard",
            topic="Confidential",
            exam_id=exam.id,
            created_by=teacher_b.id,
            is_approved=True,
            is_bank_question=True,
            is_public_practice=False,
        )
        db.add_all([q_private_b, q_exam_secret])
        db.commit()
    finally:
        db.close()

    # 1. Unauthenticated / Student access to Teacher Question Bank endpoint MUST be denied
    assert (await client.get("/api/v1/kb/questions/bank")).status_code == 401
    assert (
        await client.get("/api/v1/kb/questions/bank", headers=student_auth)
    ).status_code == 403
    assert (
        await client.post(
            "/api/v1/kb/questions/bank",
            headers=student_auth,
            json={
                "question_text": "Hack",
                "options_json": json.dumps(["A", "B", "C", "D"]),
                "correct_answer": "A",
            },
        )
    ).status_code == 403

    # 2. Teacher A sees curated questions, never Teacher B's private or confidential exam Qs
    t_bank = await client.get("/api/v1/kb/questions/bank", headers=teacher_auth)
    assert t_bank.status_code == 200
    t_qs = t_bank.json()
    assert isinstance(t_qs, list)
    assert len(t_qs) >= 20
    t_prompts = {q["question_text"] for q in t_qs}
    assert "SECRET_TEACHER_B_QUESTION: Confidential formula?" not in t_prompts
    assert "CONFIDENTIAL_EXAM_QUESTION: Leak check?" not in t_prompts

    # 3. Teacher A creates their own private bank question
    create_q = await client.post(
        "/api/v1/kb/questions/bank",
        headers=teacher_auth,
        json={
            "question_text": "TEACHER_A_PRIVATE: Time complexity of Merge Sort?",
            "question_type": "MCQ",
            "options_json": json.dumps(["O(n)", "O(n log n)", "O(n^2)", "O(log n)"]),
            "correct_answer": "O(n log n)",
            "explanation": "Divide and conquer across log n levels doing O(n) merge.",
            "difficulty": "medium",
            "topic": "Sorting",
            "category": "dsa",
            "company_name": "TCS",
        },
    )
    assert create_q.status_code == 200
    teacher_a_q_id = create_q.json()["id"]

    # Teacher A now sees their own created question in their bank
    t_bank_after = await client.get("/api/v1/kb/questions/bank", headers=teacher_auth)
    assert "TEACHER_A_PRIVATE: Time complexity of Merge Sort?" in {
        q["question_text"] for q in t_bank_after.json()
    }

    # 4. Student practice endpoint returns ONLY public curated questions WITHOUT answers
    p_res = await client.get("/api/v1/kb/questions/practice", headers=student_auth)
    assert p_res.status_code == 200
    p_data = p_res.json()
    p_qs = p_data["items"]
    assert len(p_qs) >= 20
    p_prompts = {q["question_text"] for q in p_qs}
    assert "TEACHER_A_PRIVATE: Time complexity of Merge Sort?" not in p_prompts
    assert "SECRET_TEACHER_B_QUESTION: Confidential formula?" not in p_prompts
    assert "CONFIDENTIAL_EXAM_QUESTION: Leak check?" not in p_prompts
    for q in p_qs:
        assert "correct_answer" not in q

    # Student checking answer returns correctness + explanation only upon check
    target_q = p_qs[0]
    target_opts = json.loads(target_q["options_json"])
    check_res = await client.post(
        f"/api/v1/kb/questions/practice/{target_q['id']}/check",
        headers=student_auth,
        json={"selected_answer": target_opts[0]},
    )
    assert check_res.status_code == 200
    c_body = check_res.json()
    assert "is_correct" in c_body
    assert c_body["correct_answer"]
    assert c_body["explanation"]

    # Student attempting to check Teacher A's private question ID MUST fail 404
    leak_check = await client.post(
        f"/api/v1/kb/questions/practice/{teacher_a_q_id}/check",
        headers=student_auth,
        json={"selected_answer": "O(n log n)"},
    )
    assert leak_check.status_code == 404

    # 5. All 50 Complete Question Bank Sets (PDF + DOCX + Separated Key + No Inline Leaks)
    sets_res = await client.get("/api/v1/kb/question-bank-sets?page=1&limit=50", headers=student_auth)
    assert sets_res.status_code == 200
    sets_body = sets_res.json()
    assert sets_body["total"] == 50
    assert len(sets_body["items"]) == 50

    first_set_id = sets_body["items"][0]["id"]
    detail_res = await client.get(f"/api/v1/kb/question-bank-sets/{first_set_id}", headers=student_auth)
    assert detail_res.status_code == 200
    detail_qs = detail_res.json()["questions"]
    assert len(detail_qs) == 50
    for q in detail_qs:
        assert "correct_answer" not in q

    sol_res = await client.get(f"/api/v1/kb/question-bank-sets/{first_set_id}/solutions", headers=student_auth)
    assert sol_res.status_code == 200
    assert len(sol_res.json()["answer_key"]) == 50
    assert len(sol_res.json()["solutions"]) == 50

    qb_pdf = await client.get(f"/api/v1/kb/question-bank-sets/{first_set_id}/file?format=pdf", headers=student_auth)
    assert qb_pdf.status_code == 200
    assert qb_pdf.content[:5] == b"%PDF-"

    qb_docx = await client.get(f"/api/v1/kb/question-bank-sets/{first_set_id}/file?format=docx&download=1", headers=student_auth)
    assert qb_docx.status_code == 200
    assert qb_docx.content[:4] == b"PK\x03\x04"
