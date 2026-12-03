import pytest
from app.models.payment import PaymentOrder
from app.models.user import User
from app.utils.security import create_access_token, get_password_hash
from tests.conftest import TestingSessionLocal


@pytest.mark.anyio
async def test_admin_can_list_all_user_bills_and_download_pdf_invoices(client, student_auth, teacher_auth):
    db = TestingSessionLocal()
    try:
        student = db.query(User).filter(User.email == "student@aegeus.edu").first()
        teacher = db.query(User).filter(User.email == "teacher@aegeus.edu").first()
        assert student is not None and teacher is not None

        admin_user = User(
            email="superadmin@testoraquiz.com",
            hashed_password=get_password_hash("AdminPass!123"),
            full_name="Testora Super Admin",
            role="super_admin",
            is_active=True,
        )
        db.add(admin_user)
        db.flush()

        student_order = PaymentOrder(
            id="ord-stu-1",
            user_id=student.id,
            institution_id=student.institution_id,
            order_type="CREDIT_RECHARGE",
            plan_id="starter_recharge",
            credits_added=1000,
            amount=49900,
            subtotal_amount=42288,
            tax_amount=7612,
            currency="INR",
            status="paid",
            invoice_number="INV-STU-2026-001",
            razorpay_order_id="order_stu_001",
            razorpay_payment_id="pay_stu_001",
        )
        teacher_order = PaymentOrder(
            id="ord-tch-2",
            user_id=teacher.id,
            institution_id=teacher.institution_id,
            order_type="CREDIT_RECHARGE",
            plan_id="professional_recharge",
            credits_added=6000,
            amount=199900,
            subtotal_amount=169407,
            tax_amount=30493,
            currency="INR",
            status="created",
            invoice_number="INV-TCH-2026-002",
            razorpay_order_id="order_tch_002",
        )
        db.add_all([student_order, teacher_order])
        db.commit()

        admin_token = create_access_token(subject=admin_user.id)
        admin_headers = {"Authorization": f"Bearer {admin_token}"}
        student_id = student.id
    finally:
        db.close()

    # 1. Non-admin cannot access /admin/payments
    res_unauth = await client.get("/api/v1/admin/payments")
    assert res_unauth.status_code == 401

    res_student = await client.get("/api/v1/admin/payments", headers=student_auth)
    assert res_student.status_code == 403

    # 2. Admin can list all users' payment bills
    res_all = await client.get("/api/v1/admin/payments", headers=admin_headers)
    assert res_all.status_code == 200
    body = res_all.json()
    assert body["total"] == 2
    emails = {item["user_email"] for item in body["items"]}
    assert emails == {"student@aegeus.edu", "teacher@aegeus.edu"}
    assert body["summary"]["total_paid_orders"] == 1
    assert body["summary"]["total_revenue_inr"] == 499.0

    # 3. Filter by user_role and user_id and search
    res_stu_filter = await client.get("/api/v1/admin/payments?user_role=student", headers=admin_headers)
    assert res_stu_filter.status_code == 200
    assert res_stu_filter.json()["total"] == 1
    assert res_stu_filter.json()["items"][0]["invoice_number"] == "INV-STU-2026-001"

    res_uid_filter = await client.get(f"/api/v1/admin/payments?user_id={student_id}", headers=admin_headers)
    assert res_uid_filter.status_code == 200
    assert res_uid_filter.json()["total"] == 1

    res_search = await client.get("/api/v1/admin/payments?search=INV-TCH-2026-002", headers=admin_headers)
    assert res_search.status_code == 200
    assert res_search.json()["total"] == 1
    assert res_search.json()["items"][0]["user_role"] == "teacher"

    # 4. Admin can download PDF and view/download HTML invoice for ANY user (student paid & teacher unpaid/created)
    res_stu_pdf = await client.get("/api/v1/payments/receipt/order_stu_001/pdf", headers=admin_headers)
    assert res_stu_pdf.status_code == 200
    assert res_stu_pdf.headers["content-type"].startswith("application/pdf")
    assert 'Tax-Invoice-INV-STU-2026-001.pdf' in res_stu_pdf.headers.get("content-disposition", "")
    assert res_stu_pdf.content.startswith(b"%PDF-")

    res_tch_pdf = await client.get(
        f"/api/v1/payments/receipt/order_tch_002/pdf?token={admin_token}"
    )
    assert res_tch_pdf.status_code == 200
    assert res_tch_pdf.headers["content-type"].startswith("application/pdf")
    assert 'Tax-Invoice-INV-TCH-2026-002.pdf' in res_tch_pdf.headers.get("content-disposition", "")
    assert res_tch_pdf.content.startswith(b"%PDF-")

    res_html = await client.get("/api/v1/payments/receipt/order_tch_002/html", headers=admin_headers)
    assert res_html.status_code == 200
    assert "TAX INVOICE" in res_html.text
    assert "INV-TCH-2026-002" in res_html.text
    assert "Download PDF" in res_html.text

    res_html_dl = await client.get(
        f"/api/v1/payments/receipt/order_stu_001/html?download=1&token={admin_token}"
    )
    assert res_html_dl.status_code == 200
    assert "Tax-Invoice-INV-STU-2026-001.html" in res_html_dl.headers.get("content-disposition", "")

    # 5. Student cannot download another user's unpaid invoice PDF or HTML
    res_forbidden = await client.get("/api/v1/payments/receipt/order_tch_002/pdf", headers=student_auth)
    assert res_forbidden.status_code == 403

    res_forbidden_html = await client.get("/api/v1/payments/receipt/order_tch_002/html", headers=student_auth)
    assert res_forbidden_html.status_code == 403

    # 6. Admin can also inspect credit ledger
    res_tx = await client.get("/api/v1/admin/credits/transactions", headers=admin_headers)
    assert res_tx.status_code == 200
    assert "items" in res_tx.json()
