import json
import pytest

from app.config import settings
from app.models.institution import Institution
from app.models.mock_test import MockTest
from app.models.notification import Notification
from app.models.question import QuestionBankSet
from app.models.student_directory import DirectoryStudent, StudentDirectory
from app.models.study_material import StudyMaterial
from app.models.user import User
from app.services.mock_test_seed import seed_initial_mock_tests
from app.services.question_bank_set_seed import seed_question_bank_sets
from app.services.study_material_seed import seed_initial_study_materials
from app.services.workspace_service import bootstrap_personal_workspace
from app.utils.security import get_password_hash
from tests.conftest import TestingSessionLocal


def _make_user(db, email: str, role: str, full_name: str):
    inst = db.query(Institution).first()
    u = User(
        email=email,
        hashed_password=get_password_hash("securepassword"),
        full_name=full_name,
        role=role,
        institution_id=inst.id if inst else None,
        is_active=True,
    )
    db.add(u)
    db.commit()
    db.refresh(u)
    if role in ("teacher", "inst_admin", "super_admin"):
        bootstrap_personal_workspace(u, db)
    return u


@pytest.mark.anyio
async def test_classroom_directory_chat_permissions_sharing_and_moderation(
    client, teacher_auth, student_auth, tmp_path, monkeypatch
):
    upload_root = tmp_path / "cls_uploads"
    upload_root.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(settings, "UPLOAD_DIR", str(upload_root))

    db = TestingSessionLocal()
    try:
        teacher_b = _make_user(db, "teacher_cls_b@aegeus.edu", "teacher", "Teacher Cls B")
        outsider_student = _make_user(db, "outsider@aegeus.edu", "student", "Outsider Student")
        super_admin = _make_user(db, "admin_cls@aegeus.edu", "super_admin", "Super Admin Cls")
        assert teacher_b and outsider_student and super_admin

        seed_initial_mock_tests(db)
        seed_initial_study_materials(db)
        seed_question_bank_sets(db)

        free_note = db.query(StudyMaterial).filter(StudyMaterial.is_paid == False, StudyMaterial.is_deleted == False).first()
        paid_note = db.query(StudyMaterial).filter(StudyMaterial.is_paid == True, StudyMaterial.credit_cost > 0, StudyMaterial.is_deleted == False).first()
        qb_set = db.query(QuestionBankSet).filter(QuestionBankSet.is_deleted == False).first()
        mock_free = db.query(MockTest).filter(MockTest.is_free == True, MockTest.is_deleted == False).first()
        assert free_note and paid_note and qb_set and mock_free
        free_note_id, paid_note_id, qb_id, mock_id = free_note.id, paid_note.id, qb_set.id, mock_free.id
    finally:
        db.close()

    # Logins for outsider, teacher B, admin
    t_b_tok = (await client.post("/api/v1/auth/login", json={"email": "teacher_cls_b@aegeus.edu", "password": "securepassword"})).json()["access_token"]
    s_out_tok = (await client.post("/api/v1/auth/login", json={"email": "outsider@aegeus.edu", "password": "securepassword"})).json()["access_token"]
    adm_tok = (await client.post("/api/v1/auth/login", json={"email": "admin_cls@aegeus.edu", "password": "securepassword"})).json()["access_token"]
    t_b_auth = {"Authorization": f"Bearer {t_b_tok}"}
    s_out_auth = {"Authorization": f"Bearer {s_out_tok}"}
    adm_auth = {"Authorization": f"Bearer {adm_tok}"}

    # 1. Teacher A creates Student Directory containing student@aegeus.edu + pending_signup future student
    dir_res = await client.post(
        "/api/v1/student-directories/",
        headers=teacher_auth,
        json={
            "name": "Final Year CS Batch 2026",
            "description": "Placement cohort",
            "initial_students": [
                {"name": "Student Zero", "email": "student@aegeus.edu", "roll_number": "CS001"},
                {"name": "Future Student", "email": "future_cls@aegeus.edu", "roll_number": "CS002"},
            ],
        },
    )
    assert dir_res.status_code == 200
    dir_id = dir_res.json()["id"]

    # 2. Teacher A creates Classroom linked to Student Directory (zero duplicate accounts!)
    cls_res = await client.post(
        "/api/v1/classrooms/",
        headers=teacher_auth,
        json={
            "name": "Computer Engineering — Final Year",
            "subject_name": "Placement & Aptitude",
            "semester_batch": "Sem 8",
            "directory_id": dir_id,
        },
    )
    assert cls_res.status_code == 201
    cls_body = cls_res.json()
    cls_id = cls_body["classroom"]["id"]
    assert cls_body["imported_students"]["added"] == 2
    assert cls_body["imported_students"]["pending_signup"] == 1

    # 3. Cross-tenant & non-member strict 403 authorization guards
    assert (await client.get(f"/api/v1/classrooms/{cls_id}", headers=t_b_auth)).status_code == 403
    assert (await client.get(f"/api/v1/classrooms/{cls_id}", headers=s_out_auth)).status_code == 403
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/messages", headers=s_out_auth, json={"content": "Spam"})).status_code == 403

    # Future student registers/activates cleanly -> auto-links pending classroom membership!
    db2 = TestingSessionLocal()
    try:
        _make_user(db2, "future_cls@aegeus.edu", "student", "Future Linked Student")
    finally:
        db2.close()
    f_tok = (await client.post("/api/v1/auth/login", json={"email": "future_cls@aegeus.edu", "password": "securepassword"})).json()["access_token"]
    f_auth = {"Authorization": f"Bearer {f_tok}"}
    f_list = await client.get("/api/v1/classrooms/", headers=f_auth)
    assert f_list.status_code == 200
    assert any(c["id"] == cls_id for c in f_list.json()["classrooms"])

    # 4. Group Chat: Teacher posts, Student A replies, reacts, pins, searches, uploads attachment
    t_msg = await client.post(
        f"/api/v1/classrooms/{cls_id}/messages",
        headers=teacher_auth,
        json={"content": "Good morning! Complete this module before Monday."},
    )
    assert t_msg.status_code == 201
    t_msg_id = t_msg.json()["message"]["id"]

    # Check unread count before student reads chat
    s_list_before = await client.get("/api/v1/classrooms/", headers=student_auth)
    cls_entry = next(c for c in s_list_before.json()["classrooms"] if c["id"] == cls_id)
    assert cls_entry["unread_count"] >= 1

    s_msg = await client.post(
        f"/api/v1/classrooms/{cls_id}/messages",
        headers=student_auth,
        json={"content": "Thank you Sir! Starting now.", "reply_to_message_id": t_msg_id},
    )
    assert s_msg.status_code == 201
    s_msg_id = s_msg.json()["message"]["id"]
    assert s_msg.json()["message"]["reply_to"]["id"] == t_msg_id

    # Pin (teacher only) & reaction (student)
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/messages/{t_msg_id}/pin", headers=student_auth)).status_code == 403
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/messages/{t_msg_id}/pin", headers=teacher_auth)).status_code == 200
    rx_res = await client.post(f"/api/v1/classrooms/{cls_id}/messages/{t_msg_id}/react", headers=student_auth, json={"emoji": "👍"})
    assert rx_res.status_code == 200 and rx_res.json()["reactions"][0]["count"] == 1

    # Attachment upload & download (PDF magic header)
    up_res = await client.post(
        f"/api/v1/classrooms/{cls_id}/attachments/upload",
        headers=student_auth,
        files={"file": ("doubt.pdf", b"%PDF-1.4\n%Doubt test\n%%EOF", "application/pdf")},
    )
    assert up_res.status_code == 200
    att_url = up_res.json()["attachment_url"]
    assert (await client.get(att_url, headers=student_auth)).status_code == 200
    assert (await client.get(att_url, headers=s_out_auth)).status_code == 403

    # 5. Communication mode enforcement: Teacher Announcements Only & block student attachments
    assert (await client.patch(f"/api/v1/classrooms/{cls_id}", headers=teacher_auth, json={"chat_mode": "announcements_only", "allow_student_attachments": False})).status_code == 200
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/messages", headers=student_auth, json={"content": "Blocked text"})).status_code == 403
    assert (await client.patch(f"/api/v1/classrooms/{cls_id}", headers=teacher_auth, json={"chat_mode": "all_members", "allow_student_attachments": False})).status_code == 200
    assert (await client.post(
        f"/api/v1/classrooms/{cls_id}/attachments/upload",
        headers=student_auth,
        files={"file": ("blocked.pdf", b"%PDF-1.4\n%%EOF", "application/pdf")},
    )).status_code == 403

    # 6. Direct Resource Sharing & Payment Rule Preservation
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/resources/share", headers=teacher_auth, json={"resource_type": "study_material", "resource_id": free_note_id})).status_code == 201
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/resources/share", headers=teacher_auth, json={"resource_type": "study_material", "resource_id": paid_note_id})).status_code == 201
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/resources/share", headers=teacher_auth, json={"resource_type": "question_bank_set", "resource_id": qb_id})).status_code == 201
    assert (await client.post(f"/api/v1/classrooms/{cls_id}/resources/share", headers=teacher_auth, json={"resource_type": "mock_test", "resource_id": mock_id})).status_code == 201

    res_list = (await client.get(f"/api/v1/classrooms/{cls_id}/resources", headers=student_auth)).json()
    assert len(res_list) == 4
    paid_card = next(r for r in res_list if r["resource_id"] == paid_note_id)
    free_card = next(r for r in res_list if r["resource_id"] == free_note_id)
    assert free_card["live"]["is_unlocked"] is True
    assert paid_card["live"]["is_unlocked"] is False  # Zero credit bypass!
    assert paid_card["live"]["is_paid"] is True

    # 7. Announcements, Assignments, Submission & Teacher Review
    ann_res = await client.post(
        f"/api/v1/classrooms/{cls_id}/announcements",
        headers=teacher_auth,
        json={"title": "Placement Drive Date", "body": "TCS NQT Mock due Friday.", "priority": "urgent", "is_pinned": True},
    )
    assert ann_res.status_code == 201

    asg_res = await client.post(
        f"/api/v1/classrooms/{cls_id}/assignments",
        headers=teacher_auth,
        json={"title": "Finish QB Set 1", "task_type": "question_bank_set", "linked_resource_id": qb_id},
    )
    assert asg_res.status_code == 201
    asg_id = asg_res.json()["assignment_id"]

    sub_res = await client.post(
        f"/api/v1/classrooms/{cls_id}/assignments/{asg_id}/submit",
        headers=student_auth,
        json={"status": "completed", "response_text": "Scored 47/50!"},
    )
    assert sub_res.status_code == 200
    sub_id = sub_res.json()["submission_id"]

    rev_res = await client.post(
        f"/api/v1/classrooms/{cls_id}/assignments/{asg_id}/submissions/{sub_id}/review",
        headers=teacher_auth,
        json={"score": 96.0, "teacher_feedback": "Excellent consistency!", "status": "reviewed"},
    )
    assert rev_res.status_code == 200 and rev_res.json()["score"] == 96.0

    # Verify notification generated for Student A
    notif_res = await client.get("/api/v1/notifications/", headers=student_auth)
    assert notif_res.status_code == 200
    assert any("Placement Drive Date" in n["title"] or "Finish QB Set 1" in n["title"] for n in notif_res.json())

    # 8. Abuse Report & Admin Moderation Resolution
    rep_res = await client.post(
        f"/api/v1/classrooms/{cls_id}/messages/{s_msg_id}/report",
        headers=student_auth,
        json={"reason": "Moderation smoke check"},
    )
    assert rep_res.status_code == 200
    rep_id = rep_res.json()["report_id"]

    adm_ov = await client.get("/api/v1/classrooms/admin/overview", headers=adm_auth)
    assert adm_ov.status_code == 200 and adm_ov.json()["open_reports_count"] >= 1
    assert (await client.post(f"/api/v1/classrooms/admin/reports/{rep_id}/resolve?hide_message=true", headers=adm_auth)).status_code == 200
