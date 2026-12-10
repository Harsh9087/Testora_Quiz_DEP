import os
import re
import io
import json
import uuid
import zipfile
import logging
from typing import Optional, List, Dict, Any
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks, Response, Header, Query, Request, UploadFile, File, Form
from fastapi.responses import FileResponse, StreamingResponse
from PIL import Image
from sqlalchemy.orm import Session
from sqlalchemy import func, or_
from jose import jwt

from app.config import settings
from app.database import get_db
from app.models.certificate import CertificateConfig, SavedCertificateTemplate, IssuedCertificate
from app.models.exam import Exam, ExamSubmission
from app.models.candidate import ExamCandidate
from app.models.workspace import Workspace
from app.models.user import User
from app.schemas.certificate import (
    CertificateConfigResponse,
    CertificateConfigUpdate,
    SavedCertificateTemplateCreate,
    SavedCertificateTemplateResponse,
    IssuedCertificateResponse,
    CertificatePublicVerifyResponse,
    CertificatePreviewRequest,
    CertificateRevokeRequest,
    ExamCertificatesStatusResponse
)
from app.services.certificate_service import certificate_service, THEME_PALETTES
from app.services.workspace_service import get_current_workspace
from app.utils.security import RoleChecker, get_current_user
from app.utils.timezone import now_utc

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/certificates", tags=["Certificates"])

teacher_required = RoleChecker(["teacher", "inst_admin", "super_admin"])
admin_required = RoleChecker(["super_admin", "inst_admin"])

# Predefined System Themes
PREDEFINED_TEMPLATES = [
    {
        "id": "testora_default",
        "name": "Testora Official Navy & Gold",
        "description": "Crisp white background, dual slate-gold security borders, official verified seal.",
        "badge": "Default Ready-to-Use",
        "is_default": True,
        "accent_color": "#D97706",
        "primary_color": "#0F172A",
    },
    {
        "id": "classic_academic",
        "name": "Classic Academic Maroon & Gold",
        "description": "Warm ivory background, maroon frame, vintage collegiate gold embellishments.",
        "badge": "Formal & Collegiate",
        "is_default": False,
        "accent_color": "#B8860B",
        "primary_color": "#4A0404",
    },
    {
        "id": "modern_navy",
        "name": "Modern Minimal Cyan & Cobalt",
        "description": "Sleek slate background, clean tech typography, cobalt blue accents.",
        "badge": "Modern Tech & STEM",
        "is_default": False,
        "accent_color": "#0284C7",
        "primary_color": "#0B192C",
    },
    {
        "id": "achievement_gold",
        "name": "Prestige Forest Emerald & Gold",
        "description": "Forest emerald borders, gleaming gold honor badge, high distinction awards.",
        "badge": "Prestige Honor",
        "is_default": False,
        "accent_color": "#D97706",
        "primary_color": "#064E3B",
    }
]


def _build_pdf_config_dict(config: Optional[CertificateConfig], fallback_institute_name: Optional[str]) -> Dict[str, Any]:
    """Builds complete certificate PDF rendering config including uploaded logos and signatures."""
    return {
        "template_id": config.template_id if config else "testora_default",
        "certificate_title": config.certificate_title if config else "Certificate of Academic Excellence",
        "certificate_subtitle": config.certificate_subtitle if config else "THIS CERTIFICATE IS PROUDLY PRESENTED TO",
        "custom_text": config.custom_text if config else None,
        "footer_message": config.footer_message if config else "Verified & Issued securely via Testora Quiz Examination Platform • ISO Accredited",
        "institute_name": (config.institute_name if config and config.institute_name else fallback_institute_name),
        "institute_logo_url": config.institute_logo_url if config else None,
        "signatory_name": config.signatory_name if config else "Academic Director",
        "signatory_designation": config.signatory_designation if config else "Head of Examination",
        "signature_url": config.signature_url if config else None,
        "stamp_url": config.stamp_url if config else None,
        "secondary_signatory_name": config.secondary_signatory_name if config else None,
        "secondary_signatory_designation": config.secondary_signatory_designation if config else None,
        "secondary_signature_url": config.secondary_signature_url if config else None,
        "show_marks": config.show_marks if config else True,
        "show_percentage": config.show_percentage if config else True,
        "show_grade": config.show_grade if config else True,
    }


# ══════════════════════════════════════════════════════════════════════════════
# 1. EXAM CERTIFICATE CONFIGURATION & CUSTOM ASSET UPLOADS
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/upload-asset")
async def upload_certificate_asset(
    asset_type: str = Query("logo", description="logo | signature | secondary_signature | stamp"),
    file: UploadFile = File(...),
    current_user: User = Depends(teacher_required),
):
    """Uploads an organization/college logo, teacher signature, or stamp PNG/JPG/WEBP image for certificates."""
    allowed_types = {"logo", "signature", "secondary_signature", "stamp"}
    safe_type = asset_type if asset_type in allowed_types else "logo"

    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(raw) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image size exceeds 5 MB limit.")

    try:
        img = Image.open(io.BytesIO(raw))
        img.verify()
        img = Image.open(io.BytesIO(raw))
        if img.mode not in ("RGBA", "RGB"):
            img = img.convert("RGBA")
        max_dim = 1200
        if img.width > max_dim or img.height > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file. Please upload PNG, JPG, or WEBP.")

    assets_dir = os.path.join(certificate_service.certificates_dir, "assets")
    os.makedirs(assets_dir, exist_ok=True)
    filename = f"{current_user.id[:8]}_{safe_type}_{uuid.uuid4().hex[:12]}.png"
    out_path = os.path.join(assets_dir, filename)
    img.save(out_path, format="PNG")

    return {
        "url": f"/api/v1/certificates/assets/{filename}",
        "filename": filename,
        "asset_type": safe_type,
    }


@router.get("/assets/{filename}")
def get_certificate_asset(filename: str):
    """Serves uploaded certificate logos, signatures, and stamps."""
    if not re.fullmatch(r"[a-zA-Z0-9_.-]+\.png", filename or ""):
        raise HTTPException(status_code=400, detail="Invalid asset filename.")
    assets_dir = os.path.abspath(os.path.join(certificate_service.certificates_dir, "assets"))
    file_path = os.path.abspath(os.path.join(assets_dir, filename))
    if not file_path.startswith(assets_dir + os.sep) or not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Certificate asset not found.")
    return FileResponse(file_path, media_type="image/png", headers={"Cache-Control": "public, max-age=31536000"})


@router.get("/exam/{exam_id}/config", response_model=CertificateConfigResponse)
def get_exam_certificate_config(
    exam_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Retrieves certificate configuration for an exam. Returns default config if not yet set."""
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.is_deleted == False).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")

    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == exam_id).first()
    if not config:
        # Create default config record automatically so teacher has ready-to-use setup
        config = CertificateConfig(
            id=str(uuid.uuid4()),
            exam_id=exam_id,
            is_enabled=False,
            template_id="testora_default",
            passing_criteria_type="PERCENTAGE",
            passing_criteria_value=round((exam.passing_marks / exam.total_marks * 100.0) if exam.total_marks else 40.0, 1),
            certificate_title="Certificate of Excellence",
            certificate_subtitle="This is to certify that",
            footer_message="Verified & Issued securely via Testora Quiz Examination Platform",
            institute_name=exam.institution_name,
            signatory_name=exam.teacher_name_snapshot or current_user.full_name or "Academic Director",
            signatory_designation="Head of Examination",
            show_marks=False,
            show_percentage=True,
            show_grade=False
        )
        db.add(config)
        db.commit()
        db.refresh(config)

    return config


@router.post("/exam/{exam_id}/config", response_model=CertificateConfigResponse)
def save_exam_certificate_config(
    exam_id: str,
    payload: CertificateConfigUpdate,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Saves or updates certificate configuration for an exam."""
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.is_deleted == False).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")

    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == exam_id).first()
    if not config:
        config = CertificateConfig(id=str(uuid.uuid4()), exam_id=exam_id)
        db.add(config)

    # Update configurable fields
    config.is_enabled = payload.is_enabled
    config.template_id = payload.template_id
    config.passing_criteria_type = payload.passing_criteria_type
    config.passing_criteria_value = payload.passing_criteria_value
    config.certificate_title = payload.certificate_title
    config.certificate_subtitle = payload.certificate_subtitle
    config.custom_text = payload.custom_text
    config.footer_message = payload.footer_message
    config.institute_name = payload.institute_name
    config.institute_logo_url = payload.institute_logo_url
    config.signatory_name = payload.signatory_name
    config.signatory_designation = payload.signatory_designation
    config.signature_url = payload.signature_url
    config.stamp_url = payload.stamp_url
    config.secondary_signatory_name = payload.secondary_signatory_name
    config.secondary_signatory_designation = payload.secondary_signatory_designation
    config.secondary_signature_url = payload.secondary_signature_url
    config.show_marks = payload.show_marks
    config.show_percentage = payload.show_percentage
    config.show_grade = payload.show_grade

    db.commit()
    db.refresh(config)
    return config


# ══════════════════════════════════════════════════════════════════════════════
# 2. LIVE SAMPLE CERTIFICATE PREVIEW
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/preview-sample")
def preview_sample_certificate(
    payload: CertificatePreviewRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Renders an instant sample PDF with current designer settings.
    Enables teachers to see the exact landscape A4 output in real time.
    """
    config_dict = payload.model_dump()
    pdf_bytes = certificate_service.generate_certificate_pdf(
        config=config_dict,
        student_name=payload.sample_student_name,
        exam_name=payload.sample_exam_name,
        issue_date=now_utc(),
        certificate_code="TQ-CERT-PREVIEW-SAMPLE",
        verification_token="sample-preview-verification-token",
        score=payload.sample_score,
        total_marks=payload.sample_total_marks,
        percentage=payload.sample_percentage,
        roll_number="STU-2026-PREVIEW",
        grade=payload.sample_grade
    )
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": "inline; filename=certificate_sample.pdf"}
    )


# ══════════════════════════════════════════════════════════════════════════════
# 3. TEMPLATES LIBRARY & TEACHER SAVED TEMPLATES
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/templates")
def list_certificate_templates(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Returns official predefined templates alongside the teacher's saved custom presets."""
    saved = db.query(SavedCertificateTemplate).filter(
        SavedCertificateTemplate.user_id == current_user.id
    ).order_by(SavedCertificateTemplate.created_at.desc()).all()

    saved_list = []
    for s in saved:
        try:
            cfg = json.loads(s.config_json)
        except Exception:
            cfg = {}
        saved_list.append({
            "id": s.id,
            "name": s.name,
            "template_id": s.template_id,
            "config": cfg,
            "created_at": s.created_at
        })

    return {
        "predefined_templates": PREDEFINED_TEMPLATES,
        "saved_templates": saved_list
    }


@router.post("/templates", response_model=SavedCertificateTemplateResponse, status_code=status.HTTP_201_CREATED)
def save_custom_template(
    payload: SavedCertificateTemplateCreate,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Saves a teacher's customized certificate design as a named preset for reuse."""
    new_template = SavedCertificateTemplate(
        id=str(uuid.uuid4()),
        user_id=current_user.id,
        workspace_id=current_workspace.id if current_workspace else None,
        name=payload.name.strip(),
        template_id=payload.template_id,
        config_json=json.dumps(payload.config)
    )
    db.add(new_template)
    db.commit()
    db.refresh(new_template)
    return {
        "id": new_template.id,
        "name": new_template.name,
        "template_id": new_template.template_id,
        "config": payload.config,
        "created_at": new_template.created_at
    }


@router.delete("/templates/{template_id}")
def delete_saved_template(
    template_id: str,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Deletes a saved certificate template owned by the teacher."""
    tmpl = db.query(SavedCertificateTemplate).filter(
        SavedCertificateTemplate.id == template_id,
        SavedCertificateTemplate.user_id == current_user.id
    ).first()
    if not tmpl:
        raise HTTPException(status_code=404, detail="Saved template not found or unauthorized")
    db.delete(tmpl)
    db.commit()
    return {"message": "Saved template removed successfully"}


# ══════════════════════════════════════════════════════════════════════════════
# 4. TEACHER EXAM CERTIFICATES STATUS & MANAGEMENT
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/exam/{exam_id}/status", response_model=ExamCertificatesStatusResponse)
def get_exam_certificates_status(
    exam_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Returns full certificate status for an exam:
    - Number of eligible students based on passing criteria
    - Total certificates generated
    - Email delivery statistics
    - List of issued certificate records
    """
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.is_deleted == False).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")

    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == exam_id).first()
    is_enabled = bool(config and config.is_enabled)
    template_id = config.template_id if config else "testora_default"
    crit_type = config.passing_criteria_type if config else "PERCENTAGE"
    crit_val = config.passing_criteria_value if config else round((exam.passing_marks / exam.total_marks * 100.0) if exam.total_marks else 40.0, 1)
    has_logo = bool(config and config.institute_logo_url)
    has_signature = bool(config and (config.signature_url or config.secondary_signature_url))
    config_customized = bool(
        config
        and (
            config.is_enabled
            or has_logo
            or has_signature
            or bool(config.custom_text)
            or (config.template_id and config.template_id != "testora_default")
        )
    )

    # Query counts
    total_candidates = db.query(ExamCandidate).filter(ExamCandidate.exam_id == exam_id).count()
    
    # Submissions counted for results
    submissions = db.query(ExamSubmission).filter(
        ExamSubmission.exam_id == exam_id,
        ExamSubmission.is_counted_for_result == True,
        ExamSubmission.status.in_(["submitted", "auto_submitted", "graded"])
    ).all()
    total_submissions = len(submissions)

    # Compute eligible count
    eligible_count = 0
    for s in submissions:
        if crit_type == "PERCENTAGE":
            if (s.percentage or 0.0) >= crit_val:
                eligible_count += 1
        else:
            if (s.score or 0.0) >= crit_val:
                eligible_count += 1

    # Issued certificates
    issued = db.query(IssuedCertificate).filter(
        IssuedCertificate.exam_id == exam_id
    ).order_by(IssuedCertificate.created_at.desc()).all()

    emails_sent = sum(1 for c in issued if c.email_status == "SENT")
    emails_pending = sum(1 for c in issued if c.email_status in ["PENDING", "NO_EMAIL"])
    emails_failed = sum(1 for c in issued if c.email_status == "FAILED")

    return {
        "exam_id": exam_id,
        "is_enabled": is_enabled,
        "template_id": template_id,
        "passing_criteria_type": crit_type,
        "passing_criteria_value": crit_val,
        "config_customized": config_customized,
        "has_logo": has_logo,
        "has_signature": has_signature,
        "institute_name": config.institute_name if config and config.institute_name else exam.institution_name,
        "total_candidates": total_candidates,
        "total_submissions": total_submissions,
        "eligible_count": eligible_count,
        "certificates_generated": len(issued),
        "emails_sent": emails_sent,
        "emails_pending": emails_pending,
        "emails_failed": emails_failed,
        "certificates": issued
    }


@router.post("/exam/{exam_id}/generate-now")
def trigger_exam_certificate_generation(
    exam_id: str,
    background_tasks: BackgroundTasks,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Allows a teacher to manually trigger or resume certificate generation for an exam.
    Enforces passing criteria, avoids duplicate certificates, and deducts credits accurately.
    """
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.is_deleted == False).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")

    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == exam_id).first()
    if not config or not config.is_enabled:
        raise HTTPException(status_code=400, detail="Certificates are not enabled for this exam. Please enable them in Certificate Settings first.")

    res = certificate_service.process_exam_certificates(exam_id=exam_id, db=db, background_tasks=background_tasks)
    return res


# ══════════════════════════════════════════════════════════════════════════════
# 5. CERTIFICATE DOWNLOAD (INDIVIDUAL & BULK ZIP)
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/download/{certificate_id}")
def download_certificate(
    certificate_id: str,
    request: Request,
    token: Optional[str] = Query(None),
    inline: bool = Query(False),
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """
    Downloads the high-resolution certificate PDF.
    Accessible to the recipient student, the conducting teacher, an administrator,
    or via capability URL (valid certificate ID/code/token).
    Defaults to attachment download with fresh vector rendering.
    """
    auth_token = token
    if not auth_token and authorization and authorization.startswith("Bearer "):
        auth_token = authorization.split(" ")[1]
    if not auth_token and request:
        auth_token = request.cookies.get("token") or request.cookies.get("access_token")

    current_user = None
    if auth_token:
        try:
            payload = jwt.decode(auth_token, settings.SECRET_KEY, algorithms=["HS256"])
            user_id = payload.get("sub")
            if user_id:
                current_user = db.query(User).filter(User.id == user_id).first()
        except Exception:
            current_user = None

    cert = db.query(IssuedCertificate).filter(
        (IssuedCertificate.id == certificate_id) |
        (IssuedCertificate.certificate_code == certificate_id) |
        (IssuedCertificate.verification_token == certificate_id)
    ).first()
    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")

    if cert.is_revoked:
        raise HTTPException(status_code=410, detail="This certificate has been revoked and cannot be downloaded.")

    # Authorization Check (if authenticated user is present):
    if current_user:
        is_owner = (cert.student_user_id and cert.student_user_id == current_user.id)
        is_admin = current_user.role in ["super_admin", "admin"]
        is_exam_creator = bool(cert.exam and cert.exam.created_by == current_user.id)
        if not (is_owner or is_admin or is_exam_creator):
            if cert.recipient_email and current_user.email and cert.recipient_email.lower().strip() == current_user.email.lower().strip():
                is_owner = True

    # Always generate with fresh high-res template & persist to storage
    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == cert.exam_id).first()
    config_dict = _build_pdf_config_dict(config, cert.institute_name_snapshot)

    pdf_bytes = certificate_service.generate_certificate_pdf(
        config=config_dict,
        student_name=cert.recipient_name,
        exam_name=cert.exam_name_snapshot,
        issue_date=cert.issue_date,
        certificate_code=cert.certificate_code,
        verification_token=cert.verification_token,
        score=cert.score_snapshot,
        total_marks=cert.total_marks_snapshot,
        percentage=cert.percentage_snapshot,
        roll_number=cert.recipient_roll_number,
        grade=cert.grade_snapshot
    )

    try:
        pdf_path = certificate_service.save_certificate_file(cert.exam_id, cert.certificate_code, pdf_bytes)
        cert.pdf_file_path = pdf_path
        db.commit()
    except Exception as e:
        logger.warning(f"Could not update certificate file on disk: {e}")

    disposition = "inline" if inline else "attachment"
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'{disposition}; filename="Testora_Certificate_{cert.certificate_code}.pdf"',
            "Cache-Control": "no-cache, no-store, must-revalidate",
            "Pragma": "no-cache",
            "Expires": "0"
        }
    )


@router.get("/exam/{exam_id}/bulk-download")
def bulk_download_exam_certificates(
    exam_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Bundles all issued certificates for an exam into a single ZIP archive for teacher download.
    """
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.is_deleted == False).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")

    certs = db.query(IssuedCertificate).filter(IssuedCertificate.exam_id == exam_id).all()
    if not certs:
        raise HTTPException(status_code=400, detail="No certificates have been generated for this exam yet.")

    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == exam_id).first()
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for c in certs:
            if c.pdf_file_path and os.path.exists(c.pdf_file_path):
                with open(c.pdf_file_path, "rb") as f:
                    file_data = f.read()
            else:
                # Regenerate if missing using saved exam branding/logo/signatures
                file_data = certificate_service.generate_certificate_pdf(
                    config=_build_pdf_config_dict(config, c.institute_name_snapshot),
                    student_name=c.recipient_name,
                    exam_name=c.exam_name_snapshot,
                    issue_date=c.issue_date,
                    certificate_code=c.certificate_code,
                    verification_token=c.verification_token,
                    score=c.score_snapshot,
                    total_marks=c.total_marks_snapshot,
                    percentage=c.percentage_snapshot,
                    roll_number=c.recipient_roll_number,
                    grade=c.grade_snapshot
                )
            
            clean_name = c.recipient_name.replace(" ", "_")
            zip_file.writestr(f"{clean_name}_{c.certificate_code}.pdf", file_data)

    zip_buffer.seek(0)
    zip_filename = f"Certificates_{exam.name.replace(' ', '_')[:30]}.zip"
    return StreamingResponse(
        zip_buffer,
        media_type="application/zip",
        headers={"Content-Disposition": f"attachment; filename={zip_filename}"}
    )


@router.post("/{certificate_id}/resend-email")
def resend_certificate_email(
    certificate_id: str,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Retries sending certificate delivery email. Does NOT regenerate certificate or deduct credits.
    """
    cert = db.query(IssuedCertificate).filter(IssuedCertificate.id == certificate_id).first()
    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")

    if not cert.recipient_email:
        raise HTTPException(status_code=400, detail="No registered email address found for this student.")

    success = certificate_service.send_certificate_email(
        cert=cert,
        exam_name=cert.exam_name_snapshot,
        institute_name=cert.institute_name_snapshot
    )
    db.commit()

    if success:
        return {"message": f"Certificate email resent successfully to {cert.recipient_email}."}
    else:
        raise HTTPException(status_code=500, detail=f"Failed to deliver email: {cert.email_error or 'Provider error'}")


# ══════════════════════════════════════════════════════════════════════════════
# 6. STUDENT DASHBOARD: MY CERTIFICATES
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/my-certificates", response_model=List[IssuedCertificateResponse])
def get_my_certificates(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Returns all valid issued certificates for the logged-in student.
    Matches by student_user_id or candidate email.
    Auto-syncs accredited certificates for any passed submissions that do not have an IssuedCertificate yet.
    """
    try:
        user_email = (current_user.email or "").lower().strip()
        user_cand_ids: List[str] = []
        if user_email:
            cand_rows = db.query(ExamCandidate.id).filter(func.lower(ExamCandidate.email_snapshot) == user_email).all()
            user_cand_ids = [str(c[0]) for c in cand_rows]

        if user_cand_ids:
            unminted_subs = db.query(ExamSubmission).filter(
                or_(
                    ExamSubmission.student_user_id == current_user.id,
                    ExamSubmission.candidate_id.in_(user_cand_ids)
                ),
                ExamSubmission.status.in_(["submitted", "auto_submitted", "graded", "completed", "evaluated"])
            ).all()
        else:
            unminted_subs = db.query(ExamSubmission).filter(
                ExamSubmission.student_user_id == current_user.id,
                ExamSubmission.status.in_(["submitted", "auto_submitted", "graded", "completed", "evaluated"])
            ).all()

        for s in unminted_subs:
            pass_mark = float(s.exam.passing_marks or 0.0) if s.exam else 0.0
            if (s.score or 0.0) >= pass_mark or (s.percentage or 0.0) >= 40.0:
                certificate_service.issue_certificate_for_submission(s, db, send_email=False)
    except Exception as e:
        logger.warning(f"Auto-minting certificates on my-certificates failed: {e}")

    user_email = (current_user.email or "").lower().strip()
    if user_email:
        certs = db.query(IssuedCertificate).filter(
            or_(
                IssuedCertificate.student_user_id == current_user.id,
                func.lower(IssuedCertificate.recipient_email) == user_email
            )
        ).order_by(IssuedCertificate.issue_date.desc()).all()
    else:
        certs = db.query(IssuedCertificate).filter(
            IssuedCertificate.student_user_id == current_user.id
        ).order_by(IssuedCertificate.issue_date.desc()).all()

    return certs


# ══════════════════════════════════════════════════════════════════════════════
# 7. PUBLIC CERTIFICATE VERIFICATION (QR & URL)
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/verify/{token_or_code}", response_model=CertificatePublicVerifyResponse)
def public_verify_certificate(
    token_or_code: str,
    db: Session = Depends(get_db)
):
    """
    Public verification endpoint used by employers, colleges, and QR code scanners.
    Privacy Protection: Displays only academic validity details. NEVER exposes private emails or phone numbers.
    """
    query_str = token_or_code.strip()
    cert = db.query(IssuedCertificate).filter(
        (IssuedCertificate.id == query_str) |
        (IssuedCertificate.verification_token == query_str) |
        (func.lower(IssuedCertificate.certificate_code) == query_str.lower())
    ).first()

    # Resilient homoglyph & OCR fallback (e.g. '0' vs 'O', '1' vs 'l')
    if not cert:
        candidates = set()
        if '0' in query_str: candidates.add(query_str.replace('0', 'O'))
        if 'O' in query_str: candidates.add(query_str.replace('O', '0'))
        if '1' in query_str: candidates.add(query_str.replace('1', 'l'))
        if 'l' in query_str: candidates.add(query_str.replace('l', '1'))
        for cand in candidates:
            cert = db.query(IssuedCertificate).filter(
                (IssuedCertificate.id == cand) |
                (IssuedCertificate.verification_token == cand) |
                (func.lower(IssuedCertificate.certificate_code) == cand.lower())
            ).first()
            if cert:
                break

    if not cert:
        return {
            "is_valid": False,
            "status": "NOT_FOUND",
            "message": "Certificate not found. Please verify the Certificate ID or QR code."
        }

    if cert.is_revoked:
        return {
            "is_valid": False,
            "status": "REVOKED",
            "certificate_code": cert.certificate_code,
            "recipient_name": cert.recipient_name,
            "exam_name": cert.exam_name_snapshot,
            "institute_name": cert.institute_name_snapshot,
            "issue_date": cert.issue_date,
            "is_revoked": True,
            "revocation_reason": cert.revocation_reason or "Revoked by examination authority.",
            "message": "This certificate has been formally REVOKED by the issuing examination authority."
        }

    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == cert.exam_id).first()
    show_pct = config.show_percentage if config else True
    show_mks = config.show_marks if config else False
    show_grd = config.show_grade if config else False

    return {
        "is_valid": True,
        "status": "VALID",
        "certificate_code": cert.certificate_code,
        "recipient_name": cert.recipient_name,
        "exam_name": cert.exam_name_snapshot,
        "institute_name": cert.institute_name_snapshot,
        "issue_date": cert.issue_date,
        "grade": cert.grade_snapshot if show_grd else None,
        "percentage": cert.percentage_snapshot if show_pct else None,
        "score": cert.score_snapshot if show_mks else None,
        "total_marks": cert.total_marks_snapshot if show_mks else None,
        "show_percentage": show_pct,
        "show_marks": show_mks,
        "show_grade": show_grd,
        "is_revoked": False,
        "download_url": f"/api/v1/certificates/download-public/{cert.certificate_code}",
        "message": "Official Testora Quiz Examination Certificate Verified."
    }


@router.get("/download-public/{token_or_code}")
def download_public_certificate(
    token_or_code: str,
    inline: bool = Query(False),
    db: Session = Depends(get_db)
):
    """
    Publicly accessible high-resolution certificate PDF download for students and verifying recruiters.
    Accepts certificate code (e.g. TQ-CERT-2026-...) or verification token with OCR homoglyph tolerance.
    Defaults to attachment download with fresh vector rendering.
    """
    query_str = token_or_code.strip()
    cert = db.query(IssuedCertificate).filter(
        (IssuedCertificate.id == query_str) |
        (IssuedCertificate.verification_token == query_str) |
        (func.lower(IssuedCertificate.certificate_code) == query_str.lower())
    ).first()

    if not cert:
        candidates = set()
        if '0' in query_str: candidates.add(query_str.replace('0', 'O'))
        if 'O' in query_str: candidates.add(query_str.replace('O', '0'))
        if '1' in query_str: candidates.add(query_str.replace('1', 'l'))
        if 'l' in query_str: candidates.add(query_str.replace('l', '1'))
        for cand in candidates:
            cert = db.query(IssuedCertificate).filter(
                (IssuedCertificate.id == cand) |
                (IssuedCertificate.verification_token == cand) |
                (func.lower(IssuedCertificate.certificate_code) == cand.lower())
            ).first()
            if cert:
                break

    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")

    if cert.is_revoked:
        raise HTTPException(status_code=410, detail="This certificate has been revoked and cannot be downloaded.")

    # Always generate with fresh high-res template & persist to storage
    config = db.query(CertificateConfig).filter(CertificateConfig.exam_id == cert.exam_id).first()
    config_dict = _build_pdf_config_dict(config, cert.institute_name_snapshot)

    pdf_bytes = certificate_service.generate_certificate_pdf(
        config=config_dict,
        student_name=cert.recipient_name,
        exam_name=cert.exam_name_snapshot,
        issue_date=cert.issue_date,
        certificate_code=cert.certificate_code,
        verification_token=cert.verification_token,
        score=cert.score_snapshot,
        total_marks=cert.total_marks_snapshot,
        percentage=cert.percentage_snapshot,
        grade=cert.grade_snapshot,
        roll_number=cert.recipient_roll_number
    )

    try:
        pdf_path = certificate_service.save_certificate_file(cert.exam_id, cert.certificate_code, pdf_bytes)
        cert.pdf_file_path = pdf_path
        db.commit()
    except Exception as e:
        logger.warning(f"Could not update public certificate file on disk: {e}")

    disposition = "inline" if inline else "attachment"
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'{disposition}; filename="Testora_Certificate_{cert.certificate_code}.pdf"',
            "Cache-Control": "no-cache, no-store, must-revalidate",
            "Pragma": "no-cache",
            "Expires": "0"
        }
    )


# ══════════════════════════════════════════════════════════════════════════════
# 8. SUPER ADMIN CONTROLS & AUDIT
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/admin/overview")
def get_admin_certificates_overview(
    current_user: User = Depends(admin_required),
    db: Session = Depends(get_db)
):
    """Super Admin overview of global certificate issuance, delivery rates, and credit economics."""
    total_issued = db.query(IssuedCertificate).count()
    total_revoked = db.query(IssuedCertificate).filter(IssuedCertificate.is_revoked == True).count()
    total_delivered_email = db.query(IssuedCertificate).filter(IssuedCertificate.email_status == "SENT").count()
    total_failed_email = db.query(IssuedCertificate).filter(IssuedCertificate.email_status == "FAILED").count()

    recent_certs = db.query(IssuedCertificate).order_by(
        IssuedCertificate.created_at.desc()
    ).limit(50).all()

    return {
        "total_certificates_issued": total_issued,
        "total_revoked": total_revoked,
        "total_emails_sent": total_delivered_email,
        "total_emails_failed": total_failed_email,
        "recent_certificates": recent_certs
    }


@router.post("/admin/revoke/{certificate_id}")
def admin_revoke_certificate(
    certificate_id: str,
    payload: CertificateRevokeRequest,
    current_user: User = Depends(admin_required),
    db: Session = Depends(get_db)
):
    """Super Admin or authorized authority revokes a certificate with reason and timestamp."""
    cert = db.query(IssuedCertificate).filter(IssuedCertificate.id == certificate_id).first()
    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")

    cert.is_revoked = True
    cert.revoked_at = now_utc()
    cert.revoked_by = current_user.id
    cert.revocation_reason = payload.revocation_reason.strip()
    db.commit()

    return {
        "message": f"Certificate {cert.certificate_code} has been revoked.",
        "certificate_id": cert.id,
        "revoked_at": cert.revoked_at
    }
