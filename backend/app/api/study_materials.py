import os
import json
import uuid
import mimetypes
from pathlib import Path
from typing import List, Optional, Set
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File, Request, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from pydantic import BaseModel

from jose import jwt
from app.config import settings
from app.database import get_db
from app.models.study_material import StudyMaterial, StudyMaterialUnlock, StudyMaterialBookmark
from app.models.payment import CreditTransaction
from app.models.user import User
from app.utils.security import get_current_user, RoleChecker, get_optional_current_user

router = APIRouter(prefix="/study-materials", tags=["study-materials"])
admin_required = RoleChecker(["super_admin", "inst_admin", "admin", "teacher"])

MAX_STUDY_FILE_BYTES = 25 * 1024 * 1024  # 25MB
ALLOWED_STUDY_EXTENSIONS = {".pdf", ".docx", ".txt", ".md"}
STATIC_STUDY_DIR = Path(__file__).resolve().parent.parent / "static" / "study_materials"


def _persistent_study_dir() -> Path:
    d = Path(settings.UPLOAD_DIR) / "study_materials"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _resolve_material_disk_path(file_url: Optional[str]) -> Optional[Path]:
    """
    Safely resolves a study material filename inside persistent UPLOAD_DIR/study_materials
    or bundled static/study_materials. Never touches private KB directories.
    """
    if not file_url:
        return None
    raw = file_url.strip().split("?")[0]
    fname = os.path.basename(raw)
    if not fname or fname in (".", ".."):
        return None

    for candidate_dir in (_persistent_study_dir(), STATIC_STUDY_DIR):
        candidate = (candidate_dir / fname).resolve()
        try:
            candidate.relative_to(candidate_dir.resolve())
        except ValueError:
            continue
        if candidate.is_file():
            return candidate
    return None


def _can_access_material(material: StudyMaterial, current_user: Optional[User], db: Session) -> bool:
    is_admin_or_teacher = bool(
        current_user and current_user.role in ["super_admin", "inst_admin", "admin", "teacher"]
    )
    is_super = bool(current_user and current_user.role in ["super_admin", "inst_admin", "admin"])
    is_owner = bool(current_user and material.created_by_id == current_user.id)

    if not material.is_published and not (is_super or is_owner):
        return False

    if not material.is_paid or (material.credit_cost or 0) <= 0 or is_admin_or_teacher or is_owner:
        return True

    if current_user:
        unlocked = db.query(StudyMaterialUnlock).filter(
            StudyMaterialUnlock.user_id == current_user.id,
            StudyMaterialUnlock.material_id == material.id
        ).first()
        return unlocked is not None
    return False


def _can_manage_material(material: StudyMaterial, current_user: Optional[User]) -> bool:
    if not current_user:
        return False
    if current_user.role in ["super_admin", "inst_admin", "admin"]:
        return True
    if current_user.role == "teacher" and material.created_by_id == current_user.id:
        return True
    return False


def normalize_file_url(url: Optional[str], material_id: Optional[str] = None, fmt: str = "pdf") -> Optional[str]:
    """Resolves study material paths cleanly to the authorized file endpoint or static URL."""
    if not url:
        return None
    if url.startswith("http://") or url.startswith("https://"):
        if material_id and "/static/study_materials/" not in url and "/study-materials/" not in url:
            return url
    if material_id and _resolve_material_disk_path(url) is not None:
        return f"/api/v1/study-materials/{material_id}/file?format={fmt}"
    if url.startswith("/static/"):
        return url
    return url

# Predefined standard category mappings aligned with seeded manifest slugs + aliases
STANDARD_CATEGORIES = [
    {"slug": "quantitative_aptitude", "name": "Quantitative Aptitude", "icon": "Calculator", "badge": "CORE", "badge_color": "blue"},
    {"slug": "logical_reasoning", "name": "Logical Reasoning", "icon": "Brain", "badge": "CORE", "badge_color": "purple"},
    {"slug": "verbal_ability", "name": "Verbal Ability & English", "icon": "BookOpen", "badge": "CORE", "badge_color": "green"},
    {"slug": "programming_coding", "name": "Programming & Coding", "icon": "Terminal", "badge": "CORE", "badge_color": "blue"},
    {"slug": "cs_it_subjects", "name": "Computer Science & IT", "icon": "Cpu", "badge": "TECH", "badge_color": "indigo"},
    {"slug": "company_placement", "name": "Company Placement Prep", "icon": "Building2", "badge": "HOT", "badge_color": "purple"},
    {"slug": "cat_mba", "name": "CAT & MBA Entrance", "icon": "Award", "badge": "MBA", "badge_color": "amber"},
    {"slug": "gate_prep", "name": "GATE Preparation", "icon": "Cpu", "badge": "ENG", "badge_color": "indigo"},
    {"slug": "jee_prep", "name": "JEE Main & Advanced", "icon": "Sparkles", "badge": "JEE", "badge_color": "blue"},
    {"slug": "neet_ug", "name": "NEET UG Preparation", "icon": "BookOpen", "badge": "MED", "badge_color": "green"},
    {"slug": "ugc_net", "name": "UGC NET & SET", "icon": "Award", "badge": "NET", "badge_color": "purple"},
    {"slug": "govt_exams", "name": "UPSC, MPSC, SSC & Banking", "icon": "Briefcase", "badge": "GOVT", "badge_color": "amber"},
    {"slug": "interview_career", "name": "Interview, Resume & Career", "icon": "Briefcase", "badge": "CAREER", "badge_color": "green"},
    {"slug": "all", "name": "All Study Materials", "icon": "FolderOpen", "badge": "FREE", "badge_color": "green"},
]

CATEGORY_SLUG_ALIASES = {
    "cs_it": ["cs_it", "cs_it_subjects"],
    "cs_it_subjects": ["cs_it", "cs_it_subjects"],
    "company_notes": ["company_notes", "company_placement"],
    "company_placement": ["company_notes", "company_placement"],
    "neet_prep": ["neet_prep", "neet_ug"],
    "neet_ug": ["neet_prep", "neet_ug"],
}


def _expand_category_slugs(category: str) -> List[str]:
    return CATEGORY_SLUG_ALIASES.get(category, [category])

# Pydantic Schemas
class StudyMaterialCreate(BaseModel):
    title: str
    description: Optional[str] = None
    category: str = "company_placement"
    category_display: Optional[str] = None
    file_url: str
    file_type: str = "pdf"
    file_size_mb: Optional[float] = 1.5
    docx_url: Optional[str] = None
    docx_size_mb: Optional[float] = 0.0
    pages_count: Optional[int] = 10
    exam_name: Optional[str] = None
    company_name: Optional[str] = None
    subject: Optional[str] = None
    topic: Optional[str] = None
    difficulty: Optional[str] = "Intermediate"
    is_paid: bool = False
    credit_cost: int = 0
    badge_text: Optional[str] = None
    badge_color: Optional[str] = "purple"
    is_published: bool = True
    display_order: int = 0

class StudyMaterialUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    category_display: Optional[str] = None
    file_url: Optional[str] = None
    file_type: Optional[str] = None
    file_size_mb: Optional[float] = None
    docx_url: Optional[str] = None
    docx_size_mb: Optional[float] = None
    pages_count: Optional[int] = None
    exam_name: Optional[str] = None
    company_name: Optional[str] = None
    subject: Optional[str] = None
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    is_paid: Optional[bool] = None
    credit_cost: Optional[int] = None
    badge_text: Optional[str] = None
    badge_color: Optional[str] = None
    is_published: Optional[bool] = None
    display_order: Optional[int] = None


def _serialize_material(
    item: StudyMaterial,
    current_user: Optional[User],
    unlocked_ids: Set[str],
    bookmarked_ids: Set[str],
    is_admin: bool,
    is_teacher: bool,
) -> dict:
    is_unlocked = bool(
        (not item.is_paid)
        or (item.credit_cost or 0) <= 0
        or (item.id in unlocked_ids)
        or is_admin
        or is_teacher
        or (current_user and item.created_by_id == current_user.id)
    )
    refs = []
    if getattr(item, "references_json", None):
        try:
            refs = json.loads(item.references_json)
        except Exception:
            refs = []
    docx_url = normalize_file_url(getattr(item, "docx_url", None), item.id, fmt="docx") if is_unlocked else None
    return {
        "id": item.id,
        "title": item.title,
        "description": item.description,
        "category": item.category,
        "category_display": item.category_display,
        "file_type": item.file_type,
        "file_size_mb": item.file_size_mb,
        "docx_url": docx_url,
        "docx_size_mb": getattr(item, "docx_size_mb", 0.0) or 0.0,
        "pages_count": item.pages_count,
        "exam_name": getattr(item, "exam_name", None),
        "company_name": getattr(item, "company_name", None),
        "subject": getattr(item, "subject", None),
        "topic": getattr(item, "topic", None),
        "difficulty": getattr(item, "difficulty", None) or "Intermediate",
        "references": refs,
        "is_paid": item.is_paid,
        "credit_cost": item.credit_cost,
        "badge_text": item.badge_text,
        "badge_color": item.badge_color,
        "is_published": item.is_published,
        "downloads_count": item.downloads_count,
        "views_count": item.views_count,
        "is_unlocked": is_unlocked,
        "is_bookmarked": item.id in bookmarked_ids,
        "created_by_id": item.created_by_id,
        "can_manage": _can_manage_material(item, current_user),
        "file_url": normalize_file_url(item.file_url, item.id, fmt="pdf") if is_unlocked else None,
        "created_at": item.created_at.isoformat() if item.created_at else None,
    }

# =============================================================================
# PUBLIC & AUTHENTICATED BROWSING ENDPOINTS
# =============================================================================

@router.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    """Returns available study material categories with published counts, including custom admin categories."""
    categories_result = []
    total_materials = db.query(StudyMaterial).filter(
        StudyMaterial.is_published == True,
        StudyMaterial.is_deleted == False
    ).count()

    existing_slugs = {cat["slug"] for cat in STANDARD_CATEGORIES}

    for cat in STANDARD_CATEGORIES:
        if cat["slug"] == "all":
            continue
        slugs = _expand_category_slugs(cat["slug"])
        for alias in slugs:
            existing_slugs.add(alias)
        count = db.query(StudyMaterial).filter(
            StudyMaterial.category.in_(slugs),
            StudyMaterial.is_published == True,
            StudyMaterial.is_deleted == False
        ).count()

        categories_result.append({
            **cat,
            "count": count
        })

    # Fetch custom categories created by admin in DB
    db_custom_cats = db.query(
        StudyMaterial.category,
        StudyMaterial.category_display
    ).filter(
        StudyMaterial.is_published == True,
        StudyMaterial.is_deleted == False
    ).distinct().all()

    for cat_slug, cat_display in db_custom_cats:
        if cat_slug and cat_slug not in existing_slugs and cat_slug != "all":
            existing_slugs.add(cat_slug)
            cnt = db.query(StudyMaterial).filter(
                StudyMaterial.category == cat_slug,
                StudyMaterial.is_published == True,
                StudyMaterial.is_deleted == False
            ).count()
            categories_result.append({
                "slug": cat_slug,
                "name": cat_display or cat_slug.replace("_", " ").title(),
                "icon": "BookOpen",
                "badge": None,
                "badge_color": "blue",
                "count": cnt
            })

    # Finally add "All Study Materials"
    categories_result.append({
        "slug": "all",
        "name": "All Study Materials",
        "icon": "FolderOpen",
        "badge": "FREE",
        "badge_color": "green",
        "count": total_materials
    })

    return categories_result


@router.get("/catalog")
def get_study_materials_catalog(
    category: Optional[str] = None,
    exam_name: Optional[str] = None,
    company_name: Optional[str] = None,
    subject: Optional[str] = None,
    difficulty: Optional[str] = None,
    is_paid: Optional[bool] = None,
    bookmarked_only: bool = False,
    search: Optional[str] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(18, ge=1, le=200),
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: Session = Depends(get_db),
):
    """Paginated faceted Study Notes catalog supporting filters, bookmarks & dual PDF/DOCX metadata."""
    query = db.query(StudyMaterial).filter(StudyMaterial.is_deleted == False)
    is_admin = bool(current_user and current_user.role in ["super_admin", "inst_admin", "admin"])
    is_teacher = bool(current_user and current_user.role == "teacher")
    if is_admin:
        pass
    elif is_teacher and current_user:
        query = query.filter(or_(StudyMaterial.is_published == True, StudyMaterial.created_by_id == current_user.id))
    else:
        query = query.filter(StudyMaterial.is_published == True)

    bookmarked_ids: Set[str] = set()
    unlocked_ids: Set[str] = set()
    if current_user:
        unlocked_ids = {
            u[0] for u in db.query(StudyMaterialUnlock.material_id).filter(StudyMaterialUnlock.user_id == current_user.id).all()
        }
        bookmarked_ids = {
            b[0]
            for b in db.query(StudyMaterialBookmark.material_id).filter(
                StudyMaterialBookmark.user_id == current_user.id,
                StudyMaterialBookmark.is_deleted == False,
            ).all()
        }

    # Facets prior to filter tightening
    facet_rows = query.with_entities(
        StudyMaterial.exam_name,
        StudyMaterial.company_name,
        StudyMaterial.subject,
        StudyMaterial.difficulty,
    ).all()
    exams = sorted({r[0] for r in facet_rows if r[0]})
    companies = sorted({r[1] for r in facet_rows if r[1]})
    subjects = sorted({r[2] for r in facet_rows if r[2]})
    difficulties = sorted({r[3] for r in facet_rows if r[3]})

    if category and category != "all":
        query = query.filter(StudyMaterial.category.in_(_expand_category_slugs(category)))
    if exam_name and exam_name.lower() != "all":
        query = query.filter(func.lower(StudyMaterial.exam_name).like(f"%{exam_name.strip().lower()}%"))
    if company_name and company_name.lower() != "all":
        query = query.filter(func.lower(StudyMaterial.company_name).like(f"%{company_name.strip().lower()}%"))
    if subject and subject.lower() != "all":
        query = query.filter(func.lower(StudyMaterial.subject) == subject.strip().lower())
    if difficulty and difficulty.lower() != "all":
        query = query.filter(func.lower(StudyMaterial.difficulty) == difficulty.strip().lower())
    if is_paid is not None:
        query = query.filter(StudyMaterial.is_paid == is_paid)
    if bookmarked_only:
        if bookmarked_ids:
            query = query.filter(StudyMaterial.id.in_(bookmarked_ids))
        else:
            query = query.filter(StudyMaterial.id == "__none__")
    if search and search.strip():
        t = f"%{search.strip()}%"
        query = query.filter(
            or_(
                StudyMaterial.title.ilike(t),
                StudyMaterial.description.ilike(t),
                StudyMaterial.category_display.ilike(t),
                StudyMaterial.topic.ilike(t),
                StudyMaterial.subject.ilike(t),
                StudyMaterial.exam_name.ilike(t),
                StudyMaterial.company_name.ilike(t),
            )
        )

    total = query.count()
    offset = (page - 1) * limit
    items = query.order_by(StudyMaterial.display_order.asc(), StudyMaterial.created_at.desc()).offset(offset).limit(limit).all()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": max(1, (total + limit - 1) // limit),
        "facets": {
            "exams": exams,
            "companies": companies,
            "subjects": subjects,
            "difficulties": difficulties,
        },
        "items": [
            _serialize_material(item, current_user, unlocked_ids, bookmarked_ids, is_admin, is_teacher)
            for item in items
        ],
    }


@router.get("", response_model=None)
@router.get("/", response_model=None)
def list_study_materials(
    category: Optional[str] = None,
    is_paid: Optional[bool] = None,
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 200,
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: Session = Depends(get_db)
):
    """
    List published study materials (preserves existing array contract, defaults limit=200
    so all 110+ notes return seamlessly). Includes 'is_unlocked' and 'docx_url'.
    """
    query = db.query(StudyMaterial).filter(StudyMaterial.is_deleted == False)

    is_admin = bool(current_user and current_user.role in ["super_admin", "inst_admin", "admin"])
    is_teacher = bool(current_user and current_user.role == "teacher")
    if is_admin:
        pass
    elif is_teacher and current_user:
        query = query.filter(
            or_(StudyMaterial.is_published == True, StudyMaterial.created_by_id == current_user.id)
        )
    else:
        query = query.filter(StudyMaterial.is_published == True)

    if category and category != "all":
        query = query.filter(StudyMaterial.category.in_(_expand_category_slugs(category)))
    if is_paid is not None:
        query = query.filter(StudyMaterial.is_paid == is_paid)
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                StudyMaterial.title.ilike(search_term),
                StudyMaterial.description.ilike(search_term),
                StudyMaterial.category_display.ilike(search_term),
                StudyMaterial.category.ilike(search_term),
                StudyMaterial.topic.ilike(search_term),
                StudyMaterial.exam_name.ilike(search_term),
            )
        )

    query = query.order_by(StudyMaterial.display_order.asc(), StudyMaterial.created_at.desc())
    materials = query.offset(skip).limit(limit).all()

    unlocked_ids: Set[str] = set()
    bookmarked_ids: Set[str] = set()
    if current_user:
        unlocked_ids = {
            u[0] for u in db.query(StudyMaterialUnlock.material_id).filter(StudyMaterialUnlock.user_id == current_user.id).all()
        }
        bookmarked_ids = {
            b[0]
            for b in db.query(StudyMaterialBookmark.material_id).filter(
                StudyMaterialBookmark.user_id == current_user.id,
                StudyMaterialBookmark.is_deleted == False,
            ).all()
        }

    return [
        _serialize_material(item, current_user, unlocked_ids, bookmarked_ids, is_admin, is_teacher)
        for item in materials
    ]


@router.get("/{material_id}")
def get_study_material_detail(
    material_id: str,
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: Session = Depends(get_db)
):
    """Get single study material detail and increment view count."""
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")

    is_super = bool(current_user and current_user.role in ["super_admin", "inst_admin", "admin"])
    is_owner = bool(current_user and material.created_by_id == current_user.id)
    if not material.is_published and not (is_super or is_owner):
        raise HTTPException(status_code=403, detail="This material is currently not published.")

    # Increment views
    material.views_count = (material.views_count or 0) + 1
    db.commit()

    unlocked_ids: Set[str] = set()
    bookmarked_ids: Set[str] = set()
    if current_user:
        if db.query(StudyMaterialUnlock.id).filter(StudyMaterialUnlock.user_id == current_user.id, StudyMaterialUnlock.material_id == material.id).first():
            unlocked_ids.add(material.id)
        if db.query(StudyMaterialBookmark.id).filter(StudyMaterialBookmark.user_id == current_user.id, StudyMaterialBookmark.material_id == material.id, StudyMaterialBookmark.is_deleted == False).first():
            bookmarked_ids.add(material.id)

    is_admin = bool(current_user and current_user.role in ["super_admin", "inst_admin", "admin"])
    is_teacher = bool(current_user and current_user.role == "teacher")
    return _serialize_material(material, current_user, unlocked_ids, bookmarked_ids, is_admin, is_teacher)


def _resolve_request_user(
    request: Request,
    token_param: Optional[str],
    db: Session,
) -> Optional[User]:
    auth_header = request.headers.get("Authorization") or ""
    raw_token = None
    if auth_header.startswith("Bearer "):
        raw_token = auth_header.split(" ", 1)[1].strip()
    elif token_param:
        raw_token = token_param.strip()
    elif request.cookies:
        raw_token = (
            request.cookies.get("token")
            or request.cookies.get("access_token")
            or request.cookies.get("auth_token")
        )
    if not raw_token:
        return None
    try:
        payload = jwt.decode(
            raw_token,
            settings.SECRET_KEY,
            algorithms=["HS256"],
            options={"verify_exp": False},
        )
        user_id = payload.get("sub")
        if not user_id or payload.get("type") != "access":
            return None
        return db.query(User).filter(User.id == user_id, User.is_deleted == False).first()
    except Exception:
        return None


@router.get("/{material_id}/related")
def get_related_study_materials(
    material_id: str,
    limit: int = 4,
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: Session = Depends(get_db),
):
    material = db.query(StudyMaterial).filter(StudyMaterial.id == material_id, StudyMaterial.is_deleted == False).first()
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")
    related = (
        db.query(StudyMaterial)
        .filter(
            StudyMaterial.is_deleted == False,
            StudyMaterial.is_published == True,
            StudyMaterial.id != material.id,
            StudyMaterial.category == material.category,
        )
        .order_by(StudyMaterial.display_order.asc())
        .limit(limit)
        .all()
    )
    return [
        {
            "id": r.id,
            "title": r.title,
            "category": r.category,
            "category_display": r.category_display,
            "pages_count": r.pages_count,
            "is_paid": r.is_paid,
            "credit_cost": r.credit_cost,
            "difficulty": getattr(r, "difficulty", None),
        }
        for r in related
    ]


@router.post("/{material_id}/bookmark")
def toggle_study_material_bookmark(
    material_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    material = db.query(StudyMaterial).filter(StudyMaterial.id == material_id, StudyMaterial.is_deleted == False).first()
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")
    existing = db.query(StudyMaterialBookmark).filter(
        StudyMaterialBookmark.user_id == current_user.id,
        StudyMaterialBookmark.material_id == material_id,
    ).first()
    if existing:
        existing.is_deleted = not bool(existing.is_deleted)
        db.commit()
        return {"success": True, "is_bookmarked": not existing.is_deleted, "material_id": material_id}
    bm = StudyMaterialBookmark(id=str(uuid.uuid4()), user_id=current_user.id, material_id=material_id)
    db.add(bm)
    db.commit()
    return {"success": True, "is_bookmarked": True, "material_id": material_id}


@router.get("/{material_id}/file")
def stream_or_download_study_material(
    material_id: str,
    request: Request,
    download: bool = Query(False),
    format: str = Query("pdf"),
    token: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """
    Authorized endpoint to read online (inline) or download a study material PDF or Word DOCX.
    Enforces publish and credit-unlock permissions and serves from persistent UPLOAD_DIR or static assets.
    """
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")

    current_user = _resolve_request_user(request, token, db)
    if not _can_access_material(material, current_user, db):
        raise HTTPException(
            status_code=403,
            detail="Unlock this study material using wallet credits before reading or downloading."
        )

    want_docx = format.strip().lower() in ("docx", "word", "doc")
    chosen_url = getattr(material, "docx_url", None) if want_docx else material.file_url
    disk_path = _resolve_material_disk_path(chosen_url) or _resolve_material_disk_path(material.file_url)
    if not disk_path:
        raise HTTPException(status_code=404, detail="Study material file could not be located on server storage.")

    if download:
        material.downloads_count = (material.downloads_count or 0) + 1
        db.commit()

    media_type, _ = mimetypes.guess_type(str(disk_path))
    if disk_path.suffix.lower() == ".docx":
        media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        disposition = "attachment"
    else:
        disposition = "attachment" if download else "inline"

    safe_dl_name = "".join(c for c in material.title if c.isalnum() or c in (" ", "-", "_")).strip() or disk_path.stem
    ext = disk_path.suffix or (".docx" if want_docx else ".pdf")
    return FileResponse(
        path=str(disk_path),
        media_type=media_type or "application/pdf",
        headers={"Content-Disposition": f'{disposition}; filename="{safe_dl_name}{ext}"'}
    )


@router.get("/{material_id}/reader")
def get_study_material_reader_pages(
    material_id: str,
    request: Request,
    token: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """
    Extracts readable text pages from an authorized PDF/text study material for
    lightweight inline reading across desktop and mobile browsers.
    """
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")

    current_user = _resolve_request_user(request, token, db)
    if not _can_access_material(material, current_user, db):
        raise HTTPException(status_code=403, detail="Please unlock this study material first.")

    disk_path = _resolve_material_disk_path(material.file_url)
    if not disk_path:
        raise HTTPException(status_code=404, detail="Study material file not found.")

    pages: List[dict] = []
    ext = disk_path.suffix.lower()
    if ext == ".pdf":
        import pypdf
        reader = pypdf.PdfReader(str(disk_path))
        for idx, page in enumerate(reader.pages, start=1):
            txt = (page.extract_text() or "").strip()
            if txt:
                pages.append({"page": idx, "text": txt})
    elif ext in {".txt", ".md"}:
        txt = disk_path.read_text(encoding="utf-8", errors="ignore").strip()
        if txt:
            pages.append({"page": 1, "text": txt})

    return {
        "id": material.id,
        "title": material.title,
        "file_type": material.file_type,
        "total_pages": len(pages),
        "pages": pages,
    }


# =============================================================================
# CREDIT-BASED UNLOCK ENDPOINT
# =============================================================================

@router.post("/{material_id}/unlock")
def unlock_study_material(
    material_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Unlocks a paid study material by deducting credits from user's wallet.
    """
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")

    # Free check
    if not material.is_paid or material.credit_cost == 0:
        return {
            "success": True,
            "message": f"'{material.title}' is free and ready to access!",
            "is_unlocked": True,
            "download_url": normalize_file_url(material.file_url),
            "new_balance": current_user.total_available_credits
        }

    # Already unlocked check
    existing_unlock = db.query(StudyMaterialUnlock).filter(
        StudyMaterialUnlock.user_id == current_user.id,
        StudyMaterialUnlock.material_id == material.id
    ).first()

    if existing_unlock:
        return {
            "success": True,
            "message": f"You have already unlocked '{material.title}'!",
            "is_unlocked": True,
            "download_url": normalize_file_url(material.file_url),
            "new_balance": current_user.total_available_credits
        }

    credits_needed = material.credit_cost
    available_balance = current_user.total_available_credits

    if available_balance < credits_needed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Insufficient credits. This notes requires {credits_needed} credits, but your current balance is {available_balance} credits. Please recharge your wallet."
        )

    # Deduct bonus credits first, then main balance
    active_bonus = current_user.active_bonus_credits
    bonus_deducted = min(active_bonus, credits_needed)
    if bonus_deducted > 0:
        current_user.bonus_credits = max(0, current_user.bonus_credits - bonus_deducted)

    remainder_needed = credits_needed - bonus_deducted
    if remainder_needed > 0:
        current_user.credits_balance = max(0, (current_user.credits_balance or 0) - remainder_needed)

    # Record Credit Transaction
    new_balance = current_user.total_available_credits
    transaction = CreditTransaction(
        id=str(uuid.uuid4()),
        user_id=current_user.id,
        transaction_type="STUDY_MATERIAL_UNLOCK",
        amount_credits=-credits_needed,
        balance_after=new_balance,
        description=f"Unlocked Notes: {material.title[:50]} ({credits_needed} Credits)"
    )
    db.add(transaction)

    # Record Study Material Unlock
    unlock_record = StudyMaterialUnlock(
        id=str(uuid.uuid4()),
        user_id=current_user.id,
        material_id=material.id,
        credits_spent=credits_needed,
        unlocked_at=datetime.now(timezone.utc).isoformat()
    )
    db.add(unlock_record)

    # Increment download / access count
    material.downloads_count = (material.downloads_count or 0) + 1
    db.commit()

    return {
        "success": True,
        "message": f"Successfully unlocked '{material.title}' for {credits_needed} credits!",
        "is_unlocked": True,
        "download_url": normalize_file_url(material.file_url, material.id),
        "new_balance": new_balance
    }


@router.post("/{material_id}/download")
def record_material_download(
    material_id: str,
    db: Session = Depends(get_db)
):
    """Records download count increment."""
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()

    if material:
        material.downloads_count = (material.downloads_count or 0) + 1
        db.commit()
        return {"success": True, "downloads_count": material.downloads_count}
    return {"success": False}


# =============================================================================
# SUPER ADMIN / ADMIN CRUD & FILE UPLOAD
# =============================================================================

@router.post("/upload-file")
async def upload_study_material_file(
    file: UploadFile = File(...),
    current_user: User = Depends(admin_required)
):
    """
    Authorized Teacher or Admin uploads a PDF/DOCX/TXT/MD study note.
    Validates extension, file size, and magic header and persists under UPLOAD_DIR/study_materials.
    """
    raw_name = os.path.basename((file.filename or "study_note.pdf").strip())
    file_ext = os.path.splitext(raw_name)[1].lower()
    if file_ext not in ALLOWED_STUDY_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format '{file_ext}'. Allowed: {', '.join(sorted(ALLOWED_STUDY_EXTENSIONS))}"
        )

    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(contents) > MAX_STUDY_FILE_BYTES:
        raise HTTPException(status_code=400, detail="Study material file exceeds maximum size of 25MB.")

    if file_ext == ".pdf" and not contents.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Invalid PDF file header.")
    if file_ext == ".docx" and not contents.startswith(b"PK\x03\x04"):
        raise HTTPException(status_code=400, detail="Invalid DOCX file header.")
    if file_ext in {".txt", ".md"} and b"\x00" in contents[:2048]:
        raise HTTPException(status_code=400, detail="Binary content detected inside text file.")

    target_dir = _persistent_study_dir()
    clean_name = "".join(c for c in os.path.splitext(raw_name)[0] if c.isalnum() or c in ("-", "_")).lower() or "study_note"
    unique_filename = f"{clean_name}_{uuid.uuid4().hex[:8]}{file_ext}"
    dest_path = target_dir / unique_filename
    dest_path.write_bytes(contents)

    pages_count = 1
    if file_ext == ".pdf":
        try:
            import pypdf
            from io import BytesIO
            pages_count = max(1, len(pypdf.PdfReader(BytesIO(contents)).pages))
        except Exception:
            pages_count = 1

    file_size_mb = round(max(0.01, len(contents) / (1024 * 1024)), 2)
    file_url = f"/static/study_materials/{unique_filename}"

    return {
        "success": True,
        "file_url": file_url,
        "file_name": unique_filename,
        "file_size_mb": file_size_mb,
        "pages_count": pages_count,
        "file_type": file_ext.replace(".", "")
    }


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_study_material(
    payload: StudyMaterialCreate,
    current_user: User = Depends(admin_required),
    db: Session = Depends(get_db)
):
    """Super Admin creates a new study material."""
    category_display = payload.category_display
    if not category_display:
        matched = next((c["name"] for c in STANDARD_CATEGORIES if c["slug"] == payload.category), None)
        category_display = matched or payload.category.replace("_", " ").title()

    new_item = StudyMaterial(
        id=str(uuid.uuid4()),
        title=payload.title.strip(),
        description=payload.description.strip() if payload.description else None,
        category=payload.category,
        category_display=category_display,
        file_url=payload.file_url.strip(),
        file_type=payload.file_type.lower(),
        file_size_mb=payload.file_size_mb or 1.5,
        docx_url=payload.docx_url.strip() if payload.docx_url else None,
        docx_size_mb=payload.docx_size_mb or 0.0,
        pages_count=payload.pages_count or 10,
        exam_name=payload.exam_name,
        company_name=payload.company_name,
        subject=payload.subject,
        topic=payload.topic,
        difficulty=payload.difficulty or "Intermediate",
        is_paid=payload.is_paid,
        credit_cost=payload.credit_cost if payload.is_paid else 0,
        badge_text=payload.badge_text,
        badge_color=payload.badge_color or "purple",
        is_published=payload.is_published,
        display_order=payload.display_order,
        created_by_id=current_user.id
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return {
        "success": True,
        "message": f"Study material '{new_item.title}' created successfully!",
        "item": {
            "id": new_item.id,
            "title": new_item.title,
            "category": new_item.category,
            "is_paid": new_item.is_paid,
            "credit_cost": new_item.credit_cost,
            "file_url": new_item.file_url
        }
    }


@router.put("/{material_id}")
def update_study_material(
    material_id: str,
    payload: StudyMaterialUpdate,
    current_user: User = Depends(admin_required),
    db: Session = Depends(get_db)
):
    """Admin or owning Teacher updates an existing study material."""
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")

    if not _can_manage_material(material, current_user):
        raise HTTPException(status_code=403, detail="You can only manage study notes you created.")

    update_data = payload.model_dump(exclude_unset=True)
    if "is_paid" in update_data and not update_data["is_paid"]:
        material.credit_cost = 0

    if "category" in update_data and "category_display" not in update_data:
        matched = next((c["name"] for c in STANDARD_CATEGORIES if c["slug"] == update_data["category"]), None)
        if matched:
            material.category_display = matched

    for key, value in update_data.items():
        setattr(material, key, value)

    db.commit()
    db.refresh(material)

    return {
        "success": True,
        "message": f"Study material '{material.title}' updated successfully!",
        "item": {
            "id": material.id,
            "title": material.title,
            "category": material.category,
            "is_paid": material.is_paid,
            "credit_cost": material.credit_cost,
            "is_published": material.is_published
        }
    }


@router.delete("/{material_id}")
def delete_study_material(
    material_id: str,
    current_user: User = Depends(admin_required),
    db: Session = Depends(get_db)
):
    """Admin or owning Teacher soft-deletes a study material."""
    material = db.query(StudyMaterial).filter(
        StudyMaterial.id == material_id,
        StudyMaterial.is_deleted == False
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Study material not found.")

    if not _can_manage_material(material, current_user):
        raise HTTPException(status_code=403, detail="You can only delete study notes you created.")

    material.is_deleted = True
    material.is_published = False
    db.commit()

    return {"success": True, "message": f"Study material '{material.title}' deleted successfully."}

