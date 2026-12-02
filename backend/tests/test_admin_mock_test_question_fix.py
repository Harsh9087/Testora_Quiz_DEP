import json
import pytest
from app.models.institution import Institution
from app.models.mock_test import MockTest
from app.models.user import User
from app.utils.security import get_password_hash
from tests.conftest import TestingSessionLocal


SAMPLE_QUESTIONS = [
    {
        "id": "q_inf_1",
        "question": "If a train 120 m long crosses a pole in 6 seconds, what is its speed in km/h?",
        "options": ["60", "72", "80", "90"],
        "correct_answer": "B",
        "correct_answers": ["B"],
        "question_type": "single_choice",
        "domain": "Quantitative Aptitude",
        "difficulty": "Easy",
        "marks": 2.0,
        "negative_marks": 0.5,
        "explanation": "Speed = 120 / 6 = 20 m/s = 20 * 18 / 5 = 72 km/h.",
        "explanation_image_url": "https://example.local/expl/train.png",
        "source_details": {
            "source_type": "licensed_practice",
            "source_name": "Testora Placement Collection",
            "exam_name": "Infosys Placement",
            "exam_year": 2025,
            "verification_status": "Verified",
        },
    },
    {
        "id": "q_inf_2",
        "question": "Find the next number in the series: 2, 6, 12, 20, 30, ?",
        "options": ["40", "42", "44", "46"],
        "correct_answer": "B",
        "question_type": "single_choice",
        "domain": "Logical Reasoning",
        "difficulty": "Medium",
        "marks": 2.0,
        "negative_marks": 0.0,
        "explanation": "Differences are +4, +6, +8, +10, +12, so 30 + 12 = 42.",
        "source_details": {
            "source_type": "licensed_practice",
            "source_name": "Testora Placement Collection",
            "exam_name": "Infosys Placement",
            "exam_year": 2025,
            "verification_status": "Verified",
        },
    },
]


@pytest.fixture
def admin_users():
    db = TestingSessionLocal()
    try:
        inst = db.query(Institution).first()
        super_admin = User(
            email="superadmin@aegeus.edu",
            hashed_password=get_password_hash("securepassword"),
            full_name="Platform Super Admin",
            role="super_admin",
            institution_id=inst.id if inst else None,
            is_active=True,
        )
        inst_admin = User(
            email="instadmin@aegeus.edu",
            hashed_password=get_password_hash("securepassword"),
            full_name="Institute Admin",
            role="inst_admin",
            institution_id=inst.id if inst else None,
            is_active=True,
        )
        db.add_all([super_admin, inst_admin])
        db.commit()
        return {"super_admin": super_admin.email, "inst_admin": inst_admin.email}
    finally:
        db.close()


async def _login_headers(client, email: str, password: str = "securepassword"):
    res = await client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert res.status_code == 200, res.text
    return {"Authorization": f"Bearer {res.json()['access_token']}"}


async def _create_sample_test(client, headers, status="draft"):
    payload = {
        "title": "Infosys Pilot Verification Test",
        "description": "Pilot verification test for answer-key preservation",
        "category": "Corporate Placement Tests",
        "test_type": "Sectional Test",
        "company_name": "Infosys",
        "company_slug": "infosys",
        "visibility_target": "students_only",
        "target_section": "placement_tests",
        "status": status,
        "price_inr": 0,
        "credit_cost": 0,
        "duration_minutes": 20,
        "total_questions": len(SAMPLE_QUESTIONS),
        "total_marks": 4.0,
        "marks_per_question": 2.0,
        "negative_marking": 0.0,
        "difficulty": "Medium",
        "questions": SAMPLE_QUESTIONS,
    }
    res = await client.post("/api/v1/mock-tests/admin", json=payload, headers=headers)
    assert res.status_code == 201, res.text
    return res.json()


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_admin_detail_preserves_answers_and_explanations_while_student_stays_stripped(
    client, admin_users, student_auth
):
    sa_headers = await _login_headers(client, admin_users["super_admin"])
    ia_headers = await _login_headers(client, admin_users["inst_admin"])
    created = await _create_sample_test(client, sa_headers, status="published")
    test_id = created["id"]

    # Both super_admin and inst_admin receive full answer keys, explanations, and source provenance
    for hdrs in (sa_headers, ia_headers):
        res = await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=hdrs)
        assert res.status_code == 200, res.text
        data = res.json()
        assert len(data["questions"]) == 2
        assert data["questions"][0]["correct_answer"] == "B"
        assert data["questions"][0]["correct_answers"] == ["B"]
        assert data["questions"][0]["explanation"] == SAMPLE_QUESTIONS[0]["explanation"]
        assert data["questions"][0]["explanation_image_url"] == SAMPLE_QUESTIONS[0]["explanation_image_url"]
        assert data["questions"][0]["source_details"]["exam_name"] == "Infosys Placement"
        assert data["questions"][1]["correct_answer"] == "B"
        assert data["questions"][1]["explanation"] == SAMPLE_QUESTIONS[1]["explanation"]

    # Public/student endpoint MUST NOT expose answer keys or explanations
    student_res = await client.get(f"/api/v1/mock-tests/{test_id}", headers=student_auth)
    assert student_res.status_code == 200, student_res.text
    s_data = student_res.json()
    assert len(s_data["questions"]) == 2
    for q in s_data["questions"]:
        assert "correct_answer" not in q
        assert "correct_answers" not in q
        assert "explanation" not in q
        assert "explanation_image_url" not in q
        assert q["source_details"]["exam_name"] == "Infosys Placement"


@pytest.mark.anyio
async def test_admin_manage_questions_add_edit_delete_preserves_existing_keys(client, admin_users):
    sa_headers = await _login_headers(client, admin_users["super_admin"])
    created = await _create_sample_test(client, sa_headers, status="draft")
    test_id = created["id"]

    # Step 1: Open Manage Questions via admin endpoint
    loaded = (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=sa_headers)).json()
    questions = loaded["questions"]

    # Step 2: Append a new question (simulating Tab 2 Add Single Question)
    questions.append({
        "id": "q_inf_3",
        "question": "What is the time complexity of binary search?",
        "options": ["O(n)", "O(log n)", "O(n log n)", "O(1)"],
        "correct_answer": "B",
        "question_type": "single_choice",
        "difficulty": "Easy",
        "marks": 2.0,
        "negative_marks": 0.0,
        "explanation": "Binary search halves the search interval every step.",
    })
    put1 = await client.put(
        f"/api/v1/mock-tests/admin/{test_id}",
        json={"questions": questions, "total_questions": len(questions), "total_marks": 6.0},
        headers=sa_headers,
    )
    assert put1.status_code == 200, put1.text

    after_add = (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=sa_headers)).json()
    assert len(after_add["questions"]) == 3
    assert after_add["questions"][0]["correct_answer"] == "B"
    assert after_add["questions"][0]["explanation"] == SAMPLE_QUESTIONS[0]["explanation"]
    assert after_add["questions"][2]["correct_answer"] == "B"

    # Step 3: Delete Q2 (simulating Tab 1 Delete)
    remaining = [q for q in after_add["questions"] if q["id"] != "q_inf_2"]
    put2 = await client.put(
        f"/api/v1/mock-tests/admin/{test_id}",
        json={"questions": remaining, "total_questions": len(remaining), "total_marks": 4.0},
        headers=sa_headers,
    )
    assert put2.status_code == 200, put2.text

    after_del = (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=sa_headers)).json()
    assert [q["id"] for q in after_del["questions"]] == ["q_inf_1", "q_inf_3"]
    assert after_del["questions"][0]["correct_answer"] == "B"
    assert after_del["questions"][0]["source_details"]["exam_year"] == 2025

    # Step 4: Bulk JSON edit updating stem of Q1 (simulating Tab 3 Apply JSON)
    after_del["questions"][0]["question"] = "Updated: Train 120m crosses pole in 6s; find speed (km/h)."
    put3 = await client.put(
        f"/api/v1/mock-tests/admin/{test_id}",
        json={"questions": after_del["questions"], "total_questions": 2, "total_marks": 4.0},
        headers=sa_headers,
    )
    assert put3.status_code == 200, put3.text

    after_json = (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=sa_headers)).json()
    assert after_json["questions"][0]["question"].startswith("Updated:")
    assert after_json["questions"][0]["correct_answer"] == "B"
    assert after_json["questions"][0]["explanation"] == SAMPLE_QUESTIONS[0]["explanation"]


@pytest.mark.anyio
async def test_put_rejects_stripped_correct_answer_without_data_loss(client, admin_users):
    sa_headers = await _login_headers(client, admin_users["super_admin"])
    created = await _create_sample_test(client, sa_headers, status="draft")
    test_id = created["id"]

    # Attempt save with missing correct_answer
    stripped = [{k: v for k, v in SAMPLE_QUESTIONS[0].items() if k != "correct_answer"}]
    bad_res = await client.put(
        f"/api/v1/mock-tests/admin/{test_id}",
        json={"questions": stripped},
        headers=sa_headers,
    )
    assert bad_res.status_code == 422

    # Attempt save with blank correct_answer
    blank_res = await client.put(
        f"/api/v1/mock-tests/admin/{test_id}",
        json={"questions": [{**SAMPLE_QUESTIONS[0], "correct_answer": "   "}]},
        headers=sa_headers,
    )
    assert blank_res.status_code == 422

    # Confirm original DB state was NOT overwritten or corrupted
    db = TestingSessionLocal()
    try:
        row = db.query(MockTest).filter(MockTest.id == test_id).first()
        stored = json.loads(row.questions_json)
        assert len(stored) == 2
        assert stored[0]["correct_answer"] == "B"
        assert stored[0]["explanation"] == SAMPLE_QUESTIONS[0]["explanation"]
    finally:
        db.close()

    # Optional answer metadata omitted in a partial payload with same ID is preserved safely
    partial_with_answer = [
        {
            "id": "q_inf_1",
            "question": SAMPLE_QUESTIONS[0]["question"],
            "options": SAMPLE_QUESTIONS[0]["options"],
            "correct_answer": "B",
        }
    ]
    ok_res = await client.put(
        f"/api/v1/mock-tests/admin/{test_id}",
        json={"questions": partial_with_answer},
        headers=sa_headers,
    )
    assert ok_res.status_code == 200, ok_res.text
    check = (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=sa_headers)).json()
    assert check["questions"][0]["explanation"] == SAMPLE_QUESTIONS[0]["explanation"]
    assert check["questions"][0]["explanation_image_url"] == SAMPLE_QUESTIONS[0]["explanation_image_url"]
    assert check["questions"][0]["source_details"]["exam_name"] == "Infosys Placement"


@pytest.mark.anyio
async def test_admin_question_endpoints_enforce_role_auth_and_static_routes(
    client, admin_users, teacher_auth, student_auth
):
    sa_headers = await _login_headers(client, admin_users["super_admin"])
    created = await _create_sample_test(client, sa_headers, status="draft")
    test_id = created["id"]

    # Unauthenticated blocked
    assert (await client.get(f"/api/v1/mock-tests/admin/{test_id}")).status_code == 401
    # Student & Teacher blocked on admin detail & admin update
    assert (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=student_auth)).status_code == 403
    assert (await client.get(f"/api/v1/mock-tests/admin/{test_id}", headers=teacher_auth)).status_code == 403
    assert (
        await client.put(
            f"/api/v1/mock-tests/admin/{test_id}",
            json={"questions": SAMPLE_QUESTIONS},
            headers=student_auth,
        )
    ).status_code == 403
    assert (
        await client.put(
            f"/api/v1/mock-tests/admin/{test_id}",
            json={"questions": SAMPLE_QUESTIONS},
            headers=teacher_auth,
        )
    ).status_code == 403

    # Static /admin/stats and /admin/all routes must not be shadowed by /admin/{test_id}
    stats_res = await client.get("/api/v1/mock-tests/admin/stats", headers=sa_headers)
    assert stats_res.status_code == 200, stats_res.text
    all_res = await client.get("/api/v1/mock-tests/admin/all", headers=sa_headers)
    assert all_res.status_code == 200, all_res.text
    assert any(item["id"] == test_id for item in all_res.json())


@pytest.mark.anyio
async def test_draft_access_blocked_then_publish_and_student_grading_unchanged(
    client, admin_users, student_auth
):
    sa_headers = await _login_headers(client, admin_users["super_admin"])
    created = await _create_sample_test(client, sa_headers, status="draft")
    test_id = created["id"]

    # Student cannot access or start an unpublished draft test
    assert (await client.get(f"/api/v1/mock-tests/{test_id}", headers=student_auth)).status_code == 403
    assert (await client.post(f"/api/v1/mock-tests/{test_id}/start-free", headers=student_auth)).status_code == 403

    # Publish & verify Admin edit before student takes test
    pub_res = await client.post(f"/api/v1/mock-tests/admin/{test_id}/publish", headers=sa_headers)
    assert pub_res.status_code == 200
    assert pub_res.json()["status"] == "published"

    # Student starts free test, fetches stripped detail, submits 1 right + 1 wrong
    start_res = await client.post(f"/api/v1/mock-tests/{test_id}/start-free", headers=student_auth)
    assert start_res.status_code == 200, start_res.text

    detail_res = await client.get(f"/api/v1/mock-tests/{test_id}", headers=student_auth)
    assert detail_res.status_code == 200
    for q in detail_res.json()["questions"]:
        assert "correct_answer" not in q
        assert "explanation" not in q

    submit_res = await client.post(
        f"/api/v1/mock-tests/{test_id}/submit",
        json={"answers": {"q_inf_1": "B", "q_inf_2": "A"}},
        headers=student_auth,
    )
    assert submit_res.status_code == 200, submit_res.text
    result = submit_res.json()
    assert result["correct_count"] == 1
    assert result["incorrect_count"] == 1
    assert result["score"] == 2.0
    assert len(result["reviews"]) == 2
    assert result["reviews"][0]["correct_answer"] == "B"
    assert result["reviews"][0]["explanation"] == SAMPLE_QUESTIONS[0]["explanation"]
