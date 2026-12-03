import json
import os
import uuid
from copy import deepcopy
from typing import List, Literal, Optional

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from pydantic import BaseModel, Field
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.coupon import SystemSetting
from app.models.exam import AuditLog
from app.models.feedback import FeedbackSubmission
from app.models.user import User
from app.services.stats_service import compute_live_platform_stats
from app.utils.security import RoleChecker

router = APIRouter(tags=["showcase"])
super_admin_required = RoleChecker(["super_admin"])

SHOWCASE_SETTING_KEY = "homepage_social_proof_v1"

ALLOWED_LOGO_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MAX_LOGO_SIZE_BYTES = 3 * 1024 * 1024  # 3 MB

STATIC_LOGOS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "static",
    "showcase_logos",
)


class ShowcaseSectionConfig(BaseModel):
    key: Literal[
        "institution_network",
        "platform_statistics",
        "educator_testimonials",
        "maharashtra_network",
    ]
    title: str = Field(..., min_length=2, max_length=120)
    visible: bool = True
    order: int = Field(..., ge=1, le=10)


class ShowcaseInstitutionItem(BaseModel):
    id: str = Field(..., min_length=1, max_length=64)
    name: str = Field(..., min_length=2, max_length=180)
    city: str = Field(..., min_length=2, max_length=80)
    district: str = Field(..., min_length=2, max_length=80)
    region: str = Field(default="India", max_length=80)
    institution_type: str = Field(default="Higher & Technical Education", max_length=80)
    status: Literal["demo", "target", "verified"] = "demo"
    logo_url: Optional[str] = Field(default=None, max_length=500)
    tagline: str = Field(default="Illustrative Institutional Profile", max_length=160)
    visible: bool = True
    display_order: int = Field(default=1, ge=0, le=999)


class ShowcaseTestimonialItem(BaseModel):
    id: str = Field(..., min_length=1, max_length=64)
    educator_name: str = Field(..., min_length=2, max_length=120)
    designation: str = Field(..., min_length=2, max_length=120)
    institution: str = Field(..., min_length=2, max_length=180)
    city: str = Field(default="New Delhi, India", max_length=80)
    quote: str = Field(..., min_length=10, max_length=800)
    avatar_url: Optional[str] = Field(default=None, max_length=500)
    rating: int = Field(default=5, ge=1, le=5)
    status: Literal["demo", "verified"] = "demo"
    source_feedback_id: Optional[str] = None
    visible: bool = True
    display_order: int = Field(default=1, ge=0, le=999)


class MaharashtraNetworkCity(BaseModel):
    city: str = Field(..., min_length=2, max_length=80)
    district: str = Field(..., min_length=2, max_length=80)
    tier: str = Field(default="Regional Outreach Hub", max_length=80)
    focus: str = Field(..., min_length=4, max_length=200)
    status: Literal["target", "demo", "verified"] = "target"
    visible: bool = True
    display_order: int = Field(default=1, ge=0, le=999)


class MaharashtraNetworkConfig(BaseModel):
    badge_label: str = Field(
        default="Pan-India Outreach Network • Campuses Across All States", max_length=120
    )
    heading: str = Field(
        default="Built for Colleges, Coaching Institutes & Campuses All Over India",
        max_length=180,
    )
    subheading: str = Field(
        default=(
            "Our pan-India platform empowers schools, colleges, universities, "
            "and coaching centers nationwide—designed for low-bandwidth "
            "reliability and affordable unit economics."
        ),
        max_length=450,
    )
    cities: List[MaharashtraNetworkCity] = Field(default_factory=list)


class SocialProofConfigPayload(BaseModel):
    sections: List[ShowcaseSectionConfig]
    institutions: List[ShowcaseInstitutionItem]
    testimonials: List[ShowcaseTestimonialItem]
    maharashtra_network: MaharashtraNetworkConfig


class ApproveFeedbackRequest(BaseModel):
    approved: bool = True
    designation: Optional[str] = Field(default=None, max_length=120)
    institution: Optional[str] = Field(default=None, max_length=180)
    city: Optional[str] = Field(default=None, max_length=80)


DEFAULT_SOCIAL_PROOF_CONFIG: dict = {
    "sections": [
        {
            "key": "institution_network",
            "title": "Our Institution Network",
            "visible": True,
            "order": 1,
        },
        {
            "key": "platform_statistics",
            "title": "Live Platform Statistics",
            "visible": False,
            "order": 2,
        },
        {
            "key": "educator_testimonials",
            "title": "Educator Perspectives & Testimonials",
            "visible": True,
            "order": 3,
        },
        {
            "key": "maharashtra_network",
            "title": "Pan-India Education Outreach Network",
            "visible": False,
            "order": 4,
        },
    ],
    "institutions": [
        {
            "id": "inst-india-chandigarh",
            "name": "Shiwalik Institute of Science & Tech",
            "city": "Chandigarh",
            "district": "Chandigarh",
            "region": "Punjab & Chandigarh",
            "institution_type": "Undergraduate & PG Campus",
            "status": "demo",
            "logo_url": None,
            "tagline": "Multi-Department Assessment Blueprint",
            "visible": True,
            "display_order": 1,
        },
        {
            "id": "inst-india-kochi",
            "name": "Malabar Maritime & Engg. Academy",
            "city": "Kochi",
            "district": "Ernakulam",
            "region": "Kerala",
            "institution_type": "Engineering & Marine College",
            "status": "demo",
            "logo_url": None,
            "tagline": "Large-Scale Semester Exam Readiness",
            "visible": True,
            "display_order": 2,
        },
        {
            "id": "inst-india-guwahati",
            "name": "Brahmaputra Valley Tech Institute",
            "city": "Guwahati",
            "district": "Kamrup",
            "region": "Assam",
            "institution_type": "Engineering & Research Campus",
            "status": "demo",
            "logo_url": None,
            "tagline": "Technical & MCQ Evaluation",
            "visible": True,
            "display_order": 3,
        },
        {
            "id": "inst-india-ahmedabad",
            "name": "Sabarmati Management & Science College",
            "city": "Ahmedabad",
            "district": "Ahmedabad",
            "region": "Gujarat",
            "institution_type": "Commerce & Science University",
            "status": "demo",
            "logo_url": None,
            "tagline": "Placement & Entrance Screening Flow",
            "visible": True,
            "display_order": 4,
        },
        {
            "id": "inst-india-bhubaneswar",
            "name": "Kalinga Knowledge & Polytechnic Hub",
            "city": "Bhubaneswar",
            "district": "Khordha",
            "region": "Odisha",
            "institution_type": "Technical & Degree Institute",
            "status": "demo",
            "logo_url": None,
            "tagline": "Question Bank & Paper Studio",
            "visible": True,
            "display_order": 5,
        },
        {
            "id": "inst-india-jaipur",
            "name": "Aravalli Higher Secondary & JEE Prep",
            "city": "Jaipur",
            "district": "Jaipur",
            "region": "Rajasthan",
            "institution_type": "Class 11–12 & Foundation Hub",
            "status": "demo",
            "logo_url": None,
            "tagline": "Weekly Entrance Mock Testing",
            "visible": True,
            "display_order": 6,
        },
        {
            "id": "inst-india-hyderabad",
            "name": "Deccan Computing & AI University",
            "city": "Hyderabad",
            "district": "Hyderabad",
            "region": "Telangana",
            "institution_type": "Computer Science & Placement",
            "status": "demo",
            "logo_url": None,
            "tagline": "Automated Grading & Leaderboard",
            "visible": True,
            "display_order": 7,
        },
        {
            "id": "inst-india-bhopal",
            "name": "Vindhya Arts, Science & Law College",
            "city": "Bhopal",
            "district": "Bhopal",
            "region": "Madhya Pradesh",
            "institution_type": "Multidisciplinary Degree Campus",
            "status": "demo",
            "logo_url": None,
            "tagline": "Semester Exam & Gradebook Workflow",
            "visible": True,
            "display_order": 8,
        },
        {
            "id": "inst-india-dehradun",
            "name": "Himalayan Residential Academy",
            "city": "Dehradun",
            "district": "Dehradun",
            "region": "Uttarakhand",
            "institution_type": "Senior Secondary & Competitive",
            "status": "demo",
            "logo_url": None,
            "tagline": "Low-Bandwidth Mobile Exam Mode",
            "visible": True,
            "display_order": 9,
        },
    ],
    "testimonials": [
        {
            "id": "testi-demo-1",
            "educator_name": "Prof. R. Gill",
            "designation": "Head of Computer Applications",
            "institution": "Shiwalik Institute of Science & Tech",
            "city": "Chandigarh, India",
            "quote": (
                "Drafting balanced semester MCQ sets with automated grading saves our faculty "
                "hours every week while keeping printable question papers ready in minutes."
            ),
            "avatar_url": None,
            "rating": 5,
            "status": "demo",
            "source_feedback_id": None,
            "visible": True,
            "display_order": 1,
        },
        {
            "id": "testi-demo-2",
            "educator_name": "Dr. M. Nair",
            "designation": "Academic Coordinator",
            "institution": "Malabar Maritime & Engg. Academy",
            "city": "Kochi, Kerala",
            "quote": (
                "Students joining from metros or distant towns on budget smartphones can enter "
                "with a simple exam code and get instant analytical scorecards."
            ),
            "avatar_url": None,
            "rating": 5,
            "status": "demo",
            "source_feedback_id": None,
            "visible": True,
            "display_order": 2,
        },
        {
            "id": "testi-demo-3",
            "educator_name": "Prof. B. Baruah",
            "designation": "Placement Cell Convenor",
            "institution": "Brahmaputra Valley Tech Institute",
            "city": "Guwahati, Assam",
            "quote": (
                "Structured aptitude and technical mock test series combined with verifiable "
                "certificates give campus students nationwide real placement readiness."
            ),
            "avatar_url": None,
            "rating": 5,
            "status": "demo",
            "source_feedback_id": None,
            "visible": True,
            "display_order": 3,
        },
    ],
    "maharashtra_network": {
        "badge_label": "Pan-India Outreach Network • Campuses Across All States",
        "heading": "Connecting Colleges, Coaching Institutes & Towns Across All of India",
        "subheading": (
            "Designed for educational communities across every Indian state—bringing "
            "enterprise AI assessment workflows to metro campuses, tier-2 hubs, and emerging towns."
        ),
        "cities": [
            {
                "city": "Chandigarh",
                "district": "Chandigarh",
                "tier": "North India",
                "focus": "Universities, engineering colleges, and UPSC/SSC/JEE coaching academies",
                "status": "target",
                "visible": True,
                "display_order": 1,
            },
            {
                "city": "Kochi",
                "district": "Ernakulam (Kerala)",
                "tier": "Far South India",
                "focus": "Autonomous colleges, marine institutes & IT skill evaluations",
                "status": "target",
                "visible": True,
                "display_order": 2,
            },
            {
                "city": "Guwahati",
                "district": "Kamrup (Assam)",
                "tier": "Northeast India",
                "focus": "Technical universities, state competitive batches & low-bandwidth tests",
                "status": "target",
                "visible": True,
                "display_order": 3,
            },
            {
                "city": "Ahmedabad",
                "district": "Ahmedabad (Gujarat)",
                "tier": "West India",
                "focus": "Management campuses, commerce colleges & entrance mock series",
                "status": "target",
                "visible": True,
                "display_order": 4,
            },
            {
                "city": "Bhubaneswar",
                "district": "Khordha (Odisha)",
                "tier": "East India",
                "focus": "Engineering institutions, university departments & MCQ analytics",
                "status": "target",
                "visible": True,
                "display_order": 5,
            },
            {
                "city": "Jaipur",
                "district": "Jaipur (Rajasthan)",
                "tier": "Northwest India",
                "focus": "Higher secondary boards, NEET/JEE practice & degree colleges",
                "status": "target",
                "visible": True,
                "display_order": 6,
            },
            {
                "city": "Hyderabad",
                "district": "Hyderabad (Telangana)",
                "tier": "South-Central India",
                "focus": "Coding campuses, placement aptitude drives & faculty FDP",
                "status": "target",
                "visible": True,
                "display_order": 7,
            },
            {
                "city": "Bhopal",
                "district": "Bhopal (Madhya Pradesh)",
                "tier": "Central India",
                "focus": "Degree colleges, state PSC academies & merit assessment batches",
                "status": "target",
                "visible": True,
                "display_order": 8,
            },
            {
                "city": "Dehradun",
                "district": "Dehradun (Uttarakhand)",
                "tier": "Himalayan Region",
                "focus": "Residential schools, defence foundation & printable OMR-ready papers",
                "status": "target",
                "visible": True,
                "display_order": 9,
            },
        ],
    },
}


LEGACY_REGIONAL_DEMO_IDS = {
    "inst-demo-nagpur",
    "inst-demo-bhandara",
    "inst-demo-gondia",
    "inst-demo-wardha",
    "inst-demo-chandrapur",
    "inst-demo-amravati",
    "inst-demo-yavatmal",
    "inst-demo-akola",
    "inst-demo-gadchiroli",
}


def _load_showcase_config(db: Session) -> dict:
    setting = (
        db.query(SystemSetting)
        .filter(
            SystemSetting.key == SHOWCASE_SETTING_KEY,
            SystemSetting.is_deleted == False,
        )
        .first()
    )
    if not setting or not setting.value:
        return deepcopy(DEFAULT_SOCIAL_PROOF_CONFIG)
    try:
        parsed = json.loads(setting.value)
        validated = SocialProofConfigPayload(**parsed)
        dumped = validated.model_dump()
        inst_list = dumped.get("institutions") or []
        # Upgrade old unedited regional seed rows automatically to pan-India defaults
        if inst_list and all(i.get("id") in LEGACY_REGIONAL_DEMO_IDS for i in inst_list):
            return deepcopy(DEFAULT_SOCIAL_PROOF_CONFIG)
        return dumped
    except Exception:
        return deepcopy(DEFAULT_SOCIAL_PROOF_CONFIG)


def _detect_image_extension(content: bytes) -> Optional[str]:
    if content.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if content.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if content.startswith(b"RIFF") and content[8:12] == b"WEBP":
        return ".webp"
    return None


@router.get("/public/social-proof")
def get_public_social_proof(db: Session = Depends(get_db)):
    """
    Public endpoint returning homepage social proof sections (ordered & filtered by visibility),
    illustrative/verified institution profiles, live database stats, sample/verified testimonials,
    and Maharashtra outreach network metadata.
    """
    config = _load_showcase_config(db)
    stats = compute_live_platform_stats(db)

    sections = sorted(
        [s for s in config.get("sections", []) if s.get("visible", True)],
        key=lambda x: x.get("order", 99),
    )

    institutions = sorted(
        [i for i in config.get("institutions", []) if i.get("visible", True)],
        key=lambda x: x.get("display_order", 999),
    )

    # Merge admin-approved verified user feedback entries cleanly
    verified_feedback_rows = (
        db.query(FeedbackSubmission)
        .filter(
            FeedbackSubmission.is_deleted == False,
            FeedbackSubmission.is_public_testimonial == True,
        )
        .order_by(desc(FeedbackSubmission.reviewed_at), desc(FeedbackSubmission.created_at))
        .all()
    )

    curated_testimonials = [
        t for t in config.get("testimonials", []) if t.get("visible", True)
    ]
    tracked_feedback_ids = {
        t.get("source_feedback_id")
        for t in curated_testimonials
        if t.get("source_feedback_id")
    }

    verified_feedback_items = []
    for fb in verified_feedback_rows:
        if fb.id in tracked_feedback_ids:
            continue
        verified_feedback_items.append(
            {
                "id": f"fb-{fb.id}",
                "educator_name": fb.name,
                "designation": fb.role or fb.user_type or "Educator",
                "institution": fb.secondary_text or fb.user_type or "Verified Testora User",
                "city": "Verified Platform Feedback",
                "quote": fb.message,
                "avatar_url": None,
                "rating": fb.rating or 5,
                "status": "verified",
                "source_feedback_id": fb.id,
                "visible": True,
                "display_order": 0,
            }
        )

    all_testimonials = verified_feedback_items + sorted(
        curated_testimonials,
        key=lambda x: (0 if x.get("status") == "verified" else 1, x.get("display_order", 999)),
    )

    maharashtra = config.get("maharashtra_network", DEFAULT_SOCIAL_PROOF_CONFIG["maharashtra_network"])
    maharashtra_cities = sorted(
        [c for c in maharashtra.get("cities", []) if c.get("visible", True)],
        key=lambda x: x.get("display_order", 999),
    )

    return {
        "sections": sections,
        "institutions": institutions,
        "testimonials": all_testimonials,
        "has_verified_testimonials": any(t.get("status") == "verified" for t in all_testimonials),
        "maharashtra_network": {
            "badge_label": maharashtra.get("badge_label"),
            "heading": maharashtra.get("heading"),
            "subheading": maharashtra.get("subheading"),
            "cities": maharashtra_cities,
        },
        "stats": stats,
    }


@router.get("/admin/showcase")
def get_admin_showcase(
    current_user: User = Depends(super_admin_required),
    db: Session = Depends(get_db),
):
    """Super Admin view of full homepage social proof config plus promotable educator feedback."""
    config = _load_showcase_config(db)
    stats = compute_live_platform_stats(db)

    feedback_candidates = (
        db.query(FeedbackSubmission)
        .filter(FeedbackSubmission.is_deleted == False)
        .order_by(desc(FeedbackSubmission.created_at))
        .limit(50)
        .all()
    )

    return {
        "config": config,
        "stats": stats,
        "feedback_candidates": [
            {
                "id": fb.id,
                "feedback_code": fb.feedback_code,
                "name": fb.name,
                "email": fb.email,
                "role": fb.role,
                "user_type": fb.user_type,
                "rating": fb.rating,
                "message": fb.message,
                "status": fb.status,
                "is_public_testimonial": fb.is_public_testimonial,
                "created_at": fb.created_at.isoformat() if fb.created_at else None,
            }
            for fb in feedback_candidates
        ],
    }


@router.put("/admin/showcase")
def update_admin_showcase(
    payload: SocialProofConfigPayload,
    current_user: User = Depends(super_admin_required),
    db: Session = Depends(get_db),
):
    """Saves full social proof configuration (institutions, testimonials, section order/visibility)."""
    serialized = json.dumps(payload.model_dump(), ensure_ascii=False)

    setting = (
        db.query(SystemSetting)
        .filter(SystemSetting.key == SHOWCASE_SETTING_KEY)
        .first()
    )
    if not setting:
        setting = SystemSetting(
            key=SHOWCASE_SETTING_KEY,
            value=serialized,
            description="Homepage Institution Showcase, Testimonials & Maharashtra Outreach configuration",
            value_type="json",
            is_deleted=False,
        )
        db.add(setting)
    else:
        setting.value = serialized
        setting.value_type = "json"
        setting.is_deleted = False

    audit = AuditLog(
        user_id=current_user.id,
        action="HOMEPAGE_SHOWCASE_UPDATED",
        details=json.dumps(
            {
                "institutions_count": len(payload.institutions),
                "testimonials_count": len(payload.testimonials),
                "sections": [
                    {"key": s.key, "visible": s.visible, "order": s.order}
                    for s in payload.sections
                ],
            }
        ),
    )
    db.add(audit)
    db.commit()

    return {"success": True, "config": payload.model_dump()}


@router.post("/admin/showcase/upload-logo")
async def upload_showcase_logo(
    file: UploadFile = File(...),
    current_user: User = Depends(super_admin_required),
):
    """Uploads an institution logo or testimonial avatar image (PNG/JPG/WEBP <= 3MB)."""
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required.")

    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_LOGO_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format. Please upload PNG, JPG, or WEBP.",
        )

    content = await file.read()
    if len(content) > MAX_LOGO_SIZE_BYTES:
        raise HTTPException(status_code=400, detail="Logo file size exceeds 3 MB limit.")

    detected_ext = _detect_image_extension(content)
    if not detected_ext:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image file (magic-byte signature mismatch).",
        )

    os.makedirs(STATIC_LOGOS_DIR, exist_ok=True)
    safe_name = f"{uuid.uuid4().hex}{detected_ext}"
    dest_path = os.path.join(STATIC_LOGOS_DIR, safe_name)
    with open(dest_path, "wb") as out:
        out.write(content)

    return {"success": True, "url": f"/static/showcase_logos/{safe_name}"}


@router.post("/admin/showcase/feedback/{feedback_id}/promote")
def promote_feedback_as_testimonial(
    feedback_id: str,
    payload: ApproveFeedbackRequest,
    current_user: User = Depends(super_admin_required),
    db: Session = Depends(get_db),
):
    """Approves or revokes a verified user FeedbackSubmission as a homepage testimonial."""
    fb = (
        db.query(FeedbackSubmission)
        .filter(FeedbackSubmission.id == feedback_id, FeedbackSubmission.is_deleted == False)
        .first()
    )
    if not fb:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Feedback submission not found.")

    fb.is_public_testimonial = payload.approved
    if payload.institution:
        fb.secondary_text = payload.institution.strip()
    if payload.designation:
        fb.role = payload.designation.strip()

    db.add(
        AuditLog(
            user_id=current_user.id,
            action="TESTIMONIAL_APPROVAL_UPDATED",
            details=json.dumps(
                {
                    "feedback_id": fb.id,
                    "feedback_code": fb.feedback_code,
                    "approved": payload.approved,
                }
            ),
        )
    )
    db.commit()
    db.refresh(fb)

    return {
        "success": True,
        "feedback_id": fb.id,
        "is_public_testimonial": fb.is_public_testimonial,
    }
