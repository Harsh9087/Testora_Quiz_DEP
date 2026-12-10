import io
import uuid
from datetime import timedelta
import pytest
from PIL import Image

from app.models.exam import Exam
from app.models.institution import Course, Subject
from app.models.user import User
from app.services.certificate_service import certificate_service
from app.utils.timezone import now_utc
from tests.conftest import TestingSessionLocal


def _png_bytes(color=(30, 64, 175, 255), size=(160, 60)) -> bytes:
    buf = io.BytesIO()
    img = Image.new("RGBA", size, color)
    img.save(buf, format="PNG")
    return buf.getvalue()


@pytest.mark.anyio
async def test_certificate_asset_uploads_custom_branding_and_status_flags(
    client, teacher_auth, student_auth, tmp_path, monkeypatch
):
    cert_root = tmp_path / "certificates"
    cert_root.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(certificate_service, "certificates_dir", str(cert_root))

    # 1. Student cannot upload teacher certificate assets
    stu_up = await client.post(
        "/api/v1/certificates/upload-asset?asset_type=logo",
        headers=student_auth,
        files={"file": ("logo.png", _png_bytes(), "image/png")},
    )
    assert stu_up.status_code == 403

    # 2. Teacher uploads org/college logo, primary signature, and custom stamp
    logo_res = await client.post(
        "/api/v1/certificates/upload-asset?asset_type=logo",
        headers=teacher_auth,
        files={"file": ("college_logo.png", _png_bytes((220, 38, 38, 255), (120, 120)), "image/png")},
    )
    assert logo_res.status_code == 200
    logo_url = logo_res.json()["url"]
    assert logo_url.startswith("/api/v1/certificates/assets/")

    sig_res = await client.post(
        "/api/v1/certificates/upload-asset?asset_type=signature",
        headers=teacher_auth,
        files={"file": ("teacher_sig.png", _png_bytes((15, 23, 42, 255), (180, 50)), "image/png")},
    )
    assert sig_res.status_code == 200
    sig_url = sig_res.json()["url"]

    stamp_res = await client.post(
        "/api/v1/certificates/upload-asset?asset_type=stamp",
        headers=teacher_auth,
        files={"file": ("college_seal.png", _png_bytes((180, 83, 9, 255), (100, 100)), "image/png")},
    )
    assert stamp_res.status_code == 200
    stamp_url = stamp_res.json()["url"]

    # 3. Uploaded assets are readable and path traversal is rejected
    asset_fetch = await client.get(logo_url)
    assert asset_fetch.status_code == 200
    assert asset_fetch.headers["content-type"] == "image/png"

    bad_fetch = await client.get("/api/v1/certificates/assets/..%2F..%2Fsecret.png")
    assert bad_fetch.status_code in (400, 404)

    # 4. Create an exam to inspect initial vs customized certificate status
    db = TestingSessionLocal()
    try:
        teacher = db.query(User).filter(User.role == "teacher").first()
        subj = db.query(Subject).first()
        if not subj:
            course = db.query(Course).first()
            if not course:
                course = Course(id=str(uuid.uuid4()), name="Computer Engineering", code="CE101")
                db.add(course)
                db.flush()
            subj = Subject(id=str(uuid.uuid4()), name="Data Structures", course_id=course.id)
            db.add(subj)
            db.flush()
        now = now_utc()
        exam = Exam(
            id=str(uuid.uuid4()),
            name="Custom Branded Certificate Test",
            subject_id=subj.id,
            subject_name_snapshot="Computer Science",
            exam_code=f"CERT{uuid.uuid4().hex[:6].upper()}",
            duration_minutes=30,
            total_marks=100,
            passing_marks=40,
            start_time=now,
            end_time=now + timedelta(hours=2),
            created_by=teacher.id if teacher else None,
            institution_name="Testora Institute",
            is_published=True,
        )
        db.add(exam)
        db.commit()
        exam_id = exam.id
    finally:
        db.close()

    # Before customization -> status clearly reports not enabled, no logo, no signature
    st_before = await client.get(f"/api/v1/certificates/exam/{exam_id}/status", headers=teacher_auth)
    assert st_before.status_code == 200
    sb = st_before.json()
    assert sb["is_enabled"] is False
    assert sb["has_logo"] is False
    assert sb["has_signature"] is False
    assert sb["config_customized"] is False

    # 5. Teacher saves customized format with org logo, signature, and custom stamp
    save_res = await client.post(
        f"/api/v1/certificates/exam/{exam_id}/config",
        headers=teacher_auth,
        json={
            "is_enabled": True,
            "template_id": "classic_academic",
            "passing_criteria_type": "PERCENTAGE",
            "passing_criteria_value": 40.0,
            "certificate_title": "Honours Certificate",
            "certificate_subtitle": "Proudly presented to",
            "custom_text": "for outstanding mastery in Data Structures & Algorithms.",
            "footer_message": "Issued by Testora Quiz & Apex College",
            "institute_name": "Apex Institute of Engineering",
            "institute_logo_url": logo_url,
            "signatory_name": "Dr. Meera Kulkarni",
            "signatory_designation": "Principal",
            "signature_url": sig_url,
            "stamp_url": stamp_url,
            "secondary_signatory_name": "Prof. Rohan Joshi",
            "secondary_signatory_designation": "HOD CSE",
            "secondary_signature_url": sig_url,
            "show_marks": True,
            "show_percentage": True,
            "show_grade": True,
        },
    )
    assert save_res.status_code == 200

    st_after = await client.get(f"/api/v1/certificates/exam/{exam_id}/status", headers=teacher_auth)
    assert st_after.status_code == 200
    sa = st_after.json()
    assert sa["is_enabled"] is True
    assert sa["has_logo"] is True
    assert sa["has_signature"] is True
    assert sa["config_customized"] is True
    assert sa["institute_name"] == "Apex Institute of Engineering"

    # 6. Sample PDF preview renders cleanly with custom images
    preview_res = await client.post(
        "/api/v1/certificates/preview-sample",
        headers=teacher_auth,
        json={
            "template_id": "classic_academic",
            "certificate_title": "Honours Certificate",
            "certificate_subtitle": "Proudly presented to",
            "custom_text": "for outstanding mastery in Data Structures & Algorithms.",
            "institute_name": "Apex Institute of Engineering",
            "institute_logo_url": logo_url,
            "signatory_name": "Dr. Meera Kulkarni",
            "signatory_designation": "Principal",
            "signature_url": sig_url,
            "stamp_url": stamp_url,
            "secondary_signatory_name": "Prof. Rohan Joshi",
            "secondary_signatory_designation": "HOD CSE",
            "secondary_signature_url": sig_url,
            "show_marks": True,
            "show_percentage": True,
            "show_grade": True,
            "footer_message": "Issued by Testora Quiz & Apex College",
        },
    )
    assert preview_res.status_code == 200
    assert preview_res.headers["content-type"] == "application/pdf"
    assert preview_res.content[:5] == b"%PDF-"
    assert len(preview_res.content) > 2500
