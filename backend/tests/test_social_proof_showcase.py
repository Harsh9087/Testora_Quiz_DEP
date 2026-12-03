import os
import pytest
from app.models.user import User, Student
from app.models.institution import Institution
from app.models.exam import Exam, ExamSubmission
from app.models.mock_test import MockTest, MockTestPurchase
from app.models.feedback import FeedbackSubmission
from app.utils.security import get_password_hash
from tests.conftest import TestingSessionLocal

REQUIRED_CITIES = {
    "Nagpur",
    "Bhandara",
    "Gondia",
    "Wardha",
    "Chandrapur",
    "Amravati",
    "Yavatmal",
    "Akola",
    "Gadchiroli",
}


def _seed_super_admin() -> tuple[str, str]:
    db = TestingSessionLocal()
    try:
        email = "showcase.admin@example.com"
        pwd = "AdminShowcase123!"
        admin = User(
            email=email,
            hashed_password=get_password_hash(pwd),
            full_name="Showcase Admin",
            role="super_admin",
            is_active=True,
            is_verified=True,
        )
        db.add(admin)
        db.commit()
        return email, pwd
    finally:
        db.close()


@pytest.mark.anyio
async def test_public_social_proof_defaults_and_maharashtra_cities(client):
    res = await client.get("/api/v1/public/social-proof")
    assert res.status_code == 200
    data = res.json()

    inst_cities = {item["city"] for item in data["institutions"]}
    assert REQUIRED_CITIES.issubset(inst_cities)
    assert all(item["status"] in ("demo", "target") for item in data["institutions"])

    mh_cities = {item["city"] for item in data["maharashtra_network"]["cities"]}
    assert REQUIRED_CITIES.issubset(mh_cities)
    assert all(item["status"] == "target" for item in data["maharashtra_network"]["cities"])

    assert all(t["status"] == "demo" for t in data["testimonials"])
    assert data["has_verified_testimonials"] is False

    section_keys = [s["key"] for s in data["sections"]]
    assert section_keys == [
        "institution_network",
        "platform_statistics",
        "educator_testimonials",
        "maharashtra_network",
    ]


@pytest.mark.anyio
async def test_live_platform_stats_dynamic_and_launch_stage_honesty(client):
    # Initially conftest seeds 1 teacher, 1 student, 1 institution
    res_initial = await client.get("/api/v1/public/platform-stats")
    assert res_initial.status_code == 200
    s1 = res_initial.json()
    assert s1["registered_students"] == 1
    assert s1["registered_teachers"] == 1
    assert s1["institutions_onboarded"] == 1
    assert s1["tests_created"] == 0
    assert s1["total_test_attempts"] == 0
    assert s1["is_launch_stage"] is False

    # Add a mock test -> tests_created increments dynamically
    db = TestingSessionLocal()
    try:
        mt = MockTest(
            title="Live Telemetry Verification Mock",
            category="School Examinations",
            total_questions=10,
            duration_minutes=15,
            total_marks=10,
            price_inr=0,
            is_free=True,
            status="published",
        )
        db.add(mt)
        db.commit()
        db.refresh(mt)
        mt_id = mt.id
        stu_user = db.query(User).filter(User.role == "student").first()
        stu_id = stu_user.id
    finally:
        db.close()

    s2 = (await client.get("/api/v1/public/platform-stats")).json()
    assert s2["tests_created"] == 1
    assert s2["mock_tests_created"] == 1
    assert s2["monthly_platform_activity"] >= 1

    # Pending payment orders must NOT inflate total_test_attempts or monthly_platform_activity
    db = TestingSessionLocal()
    try:
        db.add(
            MockTestPurchase(
                student_id=stu_id,
                mock_test_id=mt_id,
                amount_paid_inr=99,
                status="pending",
            )
        )
        db.commit()
    finally:
        db.close()

    s2_pending = (await client.get("/api/v1/public/platform-stats")).json()
    assert s2_pending["total_test_attempts"] == 0
    assert s2_pending["monthly_platform_activity"] == s2["monthly_platform_activity"]

    # When zero real users/tests exist, launch-stage indicator is True and numbers are strictly 0
    db = TestingSessionLocal()
    try:
        db.query(MockTestPurchase).delete()
        db.query(MockTest).delete()
        db.query(ExamSubmission).delete()
        db.query(Exam).delete()
        db.query(Student).delete()
        db.query(User).delete()
        db.query(Institution).delete()
        db.commit()
    finally:
        db.close()

    s_empty = (await client.get("/api/v1/public/platform-stats")).json()
    assert s_empty["registered_students"] == 0
    assert s_empty["registered_teachers"] == 0
    assert s_empty["institutions_onboarded"] == 0
    assert s_empty["tests_created"] == 0
    assert s_empty["total_test_attempts"] == 0
    assert s_empty["monthly_platform_activity"] == 0
    assert s_empty["is_launch_stage"] is True


@pytest.mark.anyio
async def test_admin_showcase_rbac_ordering_visibility_upload_and_verified_feedback(client, teacher_auth, student_auth):
    # Non-admins must be blocked cleanly
    assert (await client.get("/api/v1/admin/showcase")).status_code == 401
    assert (await client.get("/api/v1/admin/showcase", headers=student_auth)).status_code == 403
    assert (await client.get("/api/v1/admin/showcase", headers=teacher_auth)).status_code == 403

    email, pwd = _seed_super_admin()
    admin_login = await client.post(
        "/api/v1/auth/admin/login",
        json={"email": email, "password": pwd, "portal": "admin"},
    )
    if admin_login.status_code == 404:
        admin_login = await client.post(
            "/api/v1/auth/login",
            json={"email": email, "password": pwd},
        )
    assert admin_login.status_code == 200
    admin_headers = {"Authorization": f"Bearer {admin_login.json()['access_token']}"}

    # Fetch current showcase config
    adm_get = await client.get("/api/v1/admin/showcase", headers=admin_headers)
    assert adm_get.status_code == 200
    cfg = adm_get.json()["config"]

    # Reorder & hide maharashtra_network
    for sec in cfg["sections"]:
        if sec["key"] == "educator_testimonials":
            sec["order"] = 1
        elif sec["key"] == "institution_network":
            sec["order"] = 2
        elif sec["key"] == "platform_statistics":
            sec["order"] = 3
        elif sec["key"] == "maharashtra_network":
            sec["order"] = 4
            sec["visible"] = False

    # Upload valid PNG logo and verify magic-byte rejection of SVG/bad file
    bad_up = await client.post(
        "/api/v1/admin/showcase/upload-logo",
        headers=admin_headers,
        files={"file": ("evil.svg", b"<svg onload='alert(1)'/>", "image/svg+xml")},
    )
    assert bad_up.status_code == 400

    png_bytes = b"\x89PNG\r\n\x1a\n" + b"\x00" * 32
    ok_up = await client.post(
        "/api/v1/admin/showcase/upload-logo",
        headers=admin_headers,
        files={"file": ("campus-logo.png", png_bytes, "image/png")},
    )
    assert ok_up.status_code == 200
    logo_url = ok_up.json()["url"]
    assert logo_url.startswith("/static/showcase_logos/")

    uploaded_abs_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "app",
        logo_url.lstrip("/").replace("/", os.sep),
    )

    try:
        cfg["institutions"][0]["logo_url"] = logo_url
        cfg["institutions"][0]["status"] = "verified"

        put_res = await client.put("/api/v1/admin/showcase", headers=admin_headers, json=cfg)
        assert put_res.status_code == 200

        # Submit real educator feedback and approve as Verified Testimonial
        db = TestingSessionLocal()
        try:
            fb = FeedbackSubmission(
                feedback_code="FB-2026-VER01",
                submission_type="EXPERIENCE",
                name="Dr. M. Patil",
                email="mpatil@campus.edu",
                role="Principal",
                user_type="College or Institution",
                category="General Feedback",
                rating=5,
                message="TestoraQuiz streamlined internal assessments across three science departments seamlessly.",
                secondary_text="Nagpur Science Campus",
                status="Resolved",
                is_public_testimonial=False,
            )
            db.add(fb)
            db.commit()
            db.refresh(fb)
            fb_id = fb.id
        finally:
            db.close()

        promo_res = await client.post(
            f"/api/v1/admin/showcase/feedback/{fb_id}/promote",
            headers=admin_headers,
            json={"approved": True, "institution": "Nagpur Science Campus", "designation": "Principal"},
        )
        assert promo_res.status_code == 200
        assert promo_res.json()["is_public_testimonial"] is True

        # Verify public payload reflects new ordering, hidden section, verified institution, and verified feedback
        pub_res = await client.get("/api/v1/public/social-proof")
        assert pub_res.status_code == 200
        pub_data = pub_res.json()
        assert [s["key"] for s in pub_data["sections"]] == [
            "educator_testimonials",
            "institution_network",
            "platform_statistics",
        ]
        assert pub_data["institutions"][0]["logo_url"] == logo_url
        assert pub_data["institutions"][0]["status"] == "verified"
        assert pub_data["has_verified_testimonials"] is True
        verified_items = [t for t in pub_data["testimonials"] if t["status"] == "verified"]
        assert len(verified_items) == 1
        assert verified_items[0]["educator_name"] == "Dr. M. Patil"
        # Ensure public endpoint exposes zero sensitive user/feedback metadata
        serialized_public = str(pub_data)
        assert "mpatil@campus.edu" not in serialized_public
        assert "FB-2026-VER01" not in serialized_public
        assert "hashed_password" not in serialized_public
    finally:
        if os.path.exists(uploaded_abs_path):
            os.remove(uploaded_abs_path)
