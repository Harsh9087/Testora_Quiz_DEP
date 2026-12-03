from datetime import timedelta
import pytest
from app.models.exam import Exam
from app.models.mock_test import MockTest
from app.models.user import User
from app.services.payment_service import PaymentService, payment_service
from app.utils.timezone import now_utc
from tests.conftest import TestingSessionLocal


@pytest.mark.anyio
async def test_student_can_buy_credit_package_and_unlock_mock_test(
    client, student_auth, monkeypatch
):
    # Ensure deterministic offline simulation mode so test does not depend on outbound Razorpay HTTPS
    monkeypatch.setattr(PaymentService, "client", property(lambda self: None))

    db = TestingSessionLocal()
    try:
        student = db.query(User).filter(User.email == "student@aegeus.edu").first()
        assert student is not None
        student.credits_balance = 0
        student.bonus_credits = 0

        teacher = db.query(User).filter(User.email == "teacher@aegeus.edu").first()
        assert teacher is not None

        mock_test = MockTest(
            title="Student Wallet Paid Placement Test",
            category="Corporate Placement Tests",
            company_name="TCS",
            company_slug="tcs",
            total_questions=1,
            duration_minutes=15,
            total_marks=10,
            price_inr=99,
            credit_cost=99,
            is_free=False,
            status="published",
            target_section="placement_tests",
            visibility_target="students_only",
            questions_json='[{"id":"q1","question":"2+2?","options":["3","4","5","6"],"correct_answer":"B","marks":10}]',
        )
        exam = Exam(
            name="Teacher Only Exam",
            subject_id="cs_101",
            created_by=teacher.id,
            exam_code="TEAONLY01",
            duration_minutes=30,
            total_marks=10,
            passing_marks=4,
            start_time=now_utc(),
            end_time=now_utc() + timedelta(hours=1),
            questions_json="[]",
        )
        db.add_all([mock_test, exam])
        db.commit()
        db.refresh(mock_test)
        db.refresh(exam)
        test_id = mock_test.id
        exam_id = exam.id
    finally:
        db.close()

    # 1. Unlocking a 99-credit mock test fails cleanly before recharge
    fail_unlock = await client.post(f"/api/v1/mock-tests/{test_id}/unlock-credits", headers=student_auth)
    assert fail_unlock.status_code == 400
    assert "insufficient credits" in fail_unlock.json()["detail"].lower()

    # 2. Student can list balance & recharge packages
    bal_res = await client.get("/api/v1/payments/credits/balance", headers=student_auth)
    assert bal_res.status_code == 200
    assert bal_res.json()["credits_balance"] == 0

    pkg_res = await client.get("/api/v1/payments/credits/packages", headers=student_auth)
    assert pkg_res.status_code == 200
    pkgs = pkg_res.json()
    assert len(pkgs) >= 1
    chosen_pkg = pkgs[0]

    # 3. Student can create a credit recharge order (previously failed with 403)
    order_res = await client.post(
        "/api/v1/payments/credits/recharge-order",
        headers=student_auth,
        json={"package_id": chosen_pkg["id"]},
    )
    assert order_res.status_code == 200, order_res.text
    order_data = order_res.json()
    assert order_data["order_id"].startswith("order_rec_")

    # 4. Student can verify recharge payment cleanly & idempotently
    verify_payload = {
        "razorpay_order_id": order_data["order_id"],
        "razorpay_payment_id": "pay_student_test_001",
        "razorpay_signature": "simulated_recharge_signature",
    }
    ver_res = await client.post(
        "/api/v1/payments/credits/verify-recharge",
        headers=student_auth,
        json=verify_payload,
    )
    assert ver_res.status_code == 200, ver_res.text
    ver_data = ver_res.json()
    assert ver_data["success"] is True
    assert ver_data["credits_added"] == chosen_pkg["credits"]
    assert ver_data["new_balance"] == chosen_pkg["credits"]

    # Idempotent replay must not double-credit
    dup_res = await client.post(
        "/api/v1/payments/credits/verify-recharge",
        headers=student_auth,
        json=verify_payload,
    )
    assert dup_res.status_code == 200
    assert dup_res.json()["new_balance"] == chosen_pkg["credits"]

    # 5. Receipt reflects student buyer context
    rcpt_res = await client.get(f"/api/v1/payments/receipt/{order_data['order_id']}", headers=student_auth)
    assert rcpt_res.status_code == 200
    assert rcpt_res.json()["order_type"] == "CREDIT_RECHARGE"

    # 6. Student can now unlock the 99-credit mock test using recharged wallet credits
    ok_unlock = await client.post(f"/api/v1/mock-tests/{test_id}/unlock-credits", headers=student_auth)
    assert ok_unlock.status_code == 200, ok_unlock.text
    assert ok_unlock.json()["is_unlocked"] is True
    assert ok_unlock.json()["new_balance"] == chosen_pkg["credits"] - 99

    # 7. Teacher-only exam billing endpoints MUST still reject students with 403
    assert (await client.get(f"/api/v1/payments/exam/{exam_id}/preview", headers=student_auth)).status_code == 403
    assert (
        await client.post(f"/api/v1/payments/exam/{exam_id}/pay-with-credits", headers=student_auth)
    ).status_code == 403
