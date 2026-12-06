"""
Community & Classroom Ecosystem API:
  - Google Classroom / MS Teams / Group Chat inspired collaborative learning groups
  - Direct Student Directory integration (zero duplicate users or directories)
  - Real-time WebSocket + SQLite-safe REST chat with search, replies, edits, reactions, pins & attachments
  - Communication permissions (all_members | announcements_only | read_only) & student attachment toggle
  - Rich Shared Resource Cards for Study Notes, Question Bank Sets, Mock Tests & Published Exams
    (preserving existing pricing/credit/Razorpay unlock rules — zero bypass, zero auto-deduction)
  - Announcements & Assignments with due dates, completion tracking & teacher feedback
  - Admin Moderation & Storage Overview
"""
from __future__ import annotations

import json
import mimetypes
import os
import random
import string
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    Query,
    Request,
    UploadFile,
    WebSocket,
    WebSocketDisconnect,
    status,
)
from fastapi.responses import FileResponse
from jose import jwt
from pydantic import BaseModel
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from app.config import settings
from app.database import SessionLocal, get_db
from app.models.classroom import (
    Classroom,
    ClassroomAnnouncement,
    ClassroomAssignment,
    ClassroomAssignmentSubmission,
    ClassroomMember,
    ClassroomMessage,
    ClassroomMessageReaction,
    ClassroomMessageReport,
    ClassroomResource,
)
from app.models.exam import Exam
from app.models.mock_test import MockTest, MockTestPurchase
from app.models.question import QuestionBankSet
from app.models.student_directory import DirectoryStudent, StudentDirectory
from app.models.study_material import StudyMaterial, StudyMaterialUnlock
from app.models.user import User
from app.models.workspace import Workspace
from app.services.notification_service import create_notification
from app.services.workspace_service import get_current_workspace
from app.utils.security import RoleChecker, get_current_user
from app.utils.timezone import now_utc

router = APIRouter(prefix="/classrooms", tags=["classrooms"])
teacher_or_admin = RoleChecker(["teacher", "inst_admin", "super_admin"])

MAX_CHAT_ATTACHMENT_BYTES = 15 * 1024 * 1024  # 15 MB
ALLOWED_CHAT_EXTENSIONS = {".pdf", ".docx", ".doc", ".png", ".jpg", ".jpeg", ".txt", ".csv", ".xlsx"}


def _classroom_upload_dir() -> Path:
    d = Path(settings.UPLOAD_DIR) / "classroom_files"
    d.mkdir(parents=True, exist_ok=True)
    return d


# =============================================================================
# WEBSOCKET CONNECTION MANAGER (SHORT DB TXN BEFORE ASYNC BROADCAST)
# =============================================================================

class ClassroomWSManager:
    def __init__(self) -> None:
        self.rooms: Dict[str, List[Tuple[WebSocket, str]]] = {}

    async def connect(self, classroom_id: str, user_id: str, ws: WebSocket) -> None:
        await ws.accept()
        self.rooms.setdefault(classroom_id, []).append((ws, user_id))

    def disconnect(self, classroom_id: str, ws: WebSocket) -> None:
        conns = self.rooms.get(classroom_id)
        if not conns:
            return
        self.rooms[classroom_id] = [(sock, uid) for (sock, uid) in conns if sock is not ws]
        if not self.rooms[classroom_id]:
            self.rooms.pop(classroom_id, None)

    async def broadcast(self, classroom_id: str, event: str, payload: Dict[str, Any]) -> None:
        conns = list(self.rooms.get(classroom_id, []))
        if not conns:
            return
        msg_txt = json.dumps({"event": event, "data": payload}, ensure_ascii=False)
        dead: List[WebSocket] = []
        for sock, _ in conns:
            try:
                await sock.send_text(msg_txt)
            except Exception:
                dead.append(sock)
        for sock in dead:
            self.disconnect(classroom_id, sock)


ws_manager = ClassroomWSManager()


# =============================================================================
# AUTH / PERMISSION / SYNC HELPERS
# =============================================================================

def _gen_classroom_code() -> str:
    chars = string.ascii_uppercase + string.digits
    return "CLS-" + "".join(random.choices(chars, k=6))


def _is_admin(user: Optional[User]) -> bool:
    return bool(user and user.role in ("super_admin", "inst_admin", "admin"))


def _sync_pending_memberships(user: User, db: Session) -> None:
    """
    If a teacher added a student from StudentDirectory before the student registered
    or verified login, link their pending ClassroomMember rows strictly when user.role == 'student'.
    """
    if user.role != "student" or not user.email:
        return
    email_norm = user.email.strip().lower()
    pending = (
        db.query(ClassroomMember)
        .filter(
            ClassroomMember.is_deleted == False,
            ClassroomMember.invite_status != "removed",
            ClassroomMember.user_id.is_(None),
            func.lower(ClassroomMember.member_email) == email_norm,
        )
        .all()
    )
    if not pending:
        return
    for mem in pending:
        already = (
            db.query(ClassroomMember.id)
            .filter(
                ClassroomMember.classroom_id == mem.classroom_id,
                ClassroomMember.user_id == user.id,
                ClassroomMember.is_deleted == False,
            )
            .first()
        )
        if already:
            mem.is_deleted = True
            mem.invite_status = "removed"
        else:
            mem.user_id = user.id
            mem.member_name = user.full_name or mem.member_name
            mem.invite_status = "active"
    db.commit()


def _is_open_discussion(cls: Classroom) -> bool:
    return bool(cls and cls.code and str(cls.code).startswith("OPEN-"))


def seed_open_discussion_groups(db: Session) -> int:
    """
    Idempotently seeds 3 open Community Discussion Groups so Students and Teachers
    immediately see active chat & study discussion rooms upon opening Classrooms.
    Private teacher-managed CLS-* classrooms stay strictly invite-only.
    """
    from app.models.workspace import Workspace
    owner = (
        db.query(User)
        .filter(User.is_deleted == False, User.role.in_(["super_admin", "inst_admin", "teacher"]))
        .order_by(User.created_at.asc())
        .first()
    )
    if not owner:
        return 0
    ws = db.query(Workspace).filter(Workspace.owner_id == owner.id).first() or db.query(Workspace).first()
    if not ws:
        ws = Workspace(id=str(uuid.uuid4()), owner_id=owner.id, name="Testora Community Workspace")
        db.add(ws)
        db.flush()

    specs = [
        {
            "code": "OPEN-PLACE",
            "name": "Placement & Interview Discussion Group",
            "description": "Open peer & mentor discussion for Campus Placements (TCS NQT, Infosys, Accenture, Cognizant, Wipro), aptitude shortcuts, and HR interviews.",
            "subject_name": "Campus Placements & Aptitude",
            "department_name": "Open Discussion Group",
            "semester_batch": "Community 2026",
            "cover_color": "indigo",
            "welcome_title": "Welcome to the Placement Discussion Group!",
            "welcome_body": "Ask aptitude, coding, resume, or interview questions anytime. Teachers & peers share free study notes, mock tests, and topic sets right here.",
        },
        {
            "code": "OPEN-DSA01",
            "name": "Coding, DSA & Core CS Doubt Room",
            "description": "Collaborate on Python, Java, C++, SQL, DBMS normalization, Operating Systems, Computer Networks & OOP problems.",
            "subject_name": "Programming, DSA & CS",
            "department_name": "Open Discussion Group",
            "semester_batch": "All Branches",
            "cover_color": "blue",
            "welcome_title": "Coding & Core CS Study Lounge",
            "welcome_body": "Share algorithm ideas, SQL queries, debugging snippets, or request walkthroughs of Question Bank sets.",
        },
        {
            "code": "OPEN-EXAMS",
            "name": "Competitive Exams Forum (JEE, NEET, GATE & CAT)",
            "description": "Topic discussions, numerical derivations, formula sheets, and mock strategy across JEE, NEET UG, GATE, CAT & Govt exams.",
            "subject_name": "Competitive Exam Preparation",
            "department_name": "Open Discussion Group",
            "semester_batch": "National Forum",
            "cover_color": "emerald",
            "welcome_title": "Competitive Exam Doubt & Revision Forum",
            "welcome_body": "Post tricky Physics, Chemistry, Math, Biology, or DILR doubts and collaborate on step-by-step solutions.",
        },
    ]

    created = 0
    now = now_utc()
    for sp in specs:
        exists = db.query(Classroom.id).filter(Classroom.code == sp["code"], Classroom.is_deleted == False).first()
        if exists:
            continue
        cls = Classroom(
            id=str(uuid.uuid4()),
            name=sp["name"],
            code=sp["code"],
            description=sp["description"],
            subject_name=sp["subject_name"],
            department_name=sp["department_name"],
            semester_batch=sp["semester_batch"],
            cover_color=sp["cover_color"],
            workspace_id=ws.id,
            institution_id=owner.institution_id,
            teacher_id=owner.id,
            chat_mode="all_members",
            allow_student_attachments=True,
            last_activity_at=now,
        )
        db.add(cls)
        db.flush()

        db.add(ClassroomMember(
            id=str(uuid.uuid4()),
            classroom_id=cls.id,
            user_id=owner.id,
            member_name=owner.full_name or "Testora Mentor",
            member_email=owner.email,
            role_in_classroom="teacher",
            invite_status="active",
            last_read_at=now,
        ))
        ann = ClassroomAnnouncement(
            id=str(uuid.uuid4()),
            classroom_id=cls.id,
            author_id=owner.id,
            title=sp["welcome_title"],
            body=sp["welcome_body"],
            priority="important",
            is_pinned=True,
        )
        db.add(ann)
        db.add(ClassroomMessage(
            id=str(uuid.uuid4()),
            classroom_id=cls.id,
            sender_id=owner.id,
            message_type="text",
            content=f"{sp['welcome_title']} — {sp['welcome_body']}",
            is_pinned=True,
        ))
        created += 1

    if created:
        db.commit()
    return created


def _get_authorized_classroom(
    classroom_id: str,
    user: User,
    db: Session,
    require_manager: bool = False,
) -> Tuple[Classroom, Optional[ClassroomMember]]:
    """
    Strictly validates membership or ownership/admin privileges.
    Never exposes cross-institution or unrelated classroom data.
    """
    _sync_pending_memberships(user, db)
    cls = db.query(Classroom).filter(Classroom.id == classroom_id, Classroom.is_deleted == False).first()
    if not cls:
        raise HTTPException(status_code=404, detail="Classroom not found.")

    member = (
        db.query(ClassroomMember)
        .filter(
            ClassroomMember.classroom_id == cls.id,
            ClassroomMember.user_id == user.id,
            ClassroomMember.is_deleted == False,
            ClassroomMember.invite_status != "removed",
        )
        .first()
    )
    is_owner = cls.teacher_id == user.id
    is_co_teacher = bool(member and member.role_in_classroom in ("teacher", "co_teacher"))

    if _is_open_discussion(cls):
        if member and member.invite_status == "removed":
            raise HTTPException(status_code=403, detail="You were removed from this discussion group.")
        if not member and not is_owner:
            # Check if previously soft-removed by moderator
            removed_before = (
                db.query(ClassroomMember.id)
                .filter(
                    ClassroomMember.classroom_id == cls.id,
                    ClassroomMember.user_id == user.id,
                    ClassroomMember.invite_status == "removed",
                )
                .first()
            )
            if removed_before:
                raise HTTPException(status_code=403, detail="You were removed from this discussion group.")
            member = ClassroomMember(
                id=str(uuid.uuid4()),
                classroom_id=cls.id,
                user_id=user.id,
                member_name=user.full_name or (user.email.split("@")[0] if user.email else "Member"),
                member_email=user.email,
                role_in_classroom="co_teacher" if user.role in ("teacher", "inst_admin", "super_admin") else "student",
                invite_status="active",
                last_read_at=now_utc(),
            )
            db.add(member)
            db.commit()
            db.refresh(member)

    if user.role == "super_admin":
        return cls, member
    if user.role == "inst_admin" and cls.institution_id and user.institution_id == cls.institution_id:
        return cls, member

    if require_manager:
        if not (is_owner or is_co_teacher):
            raise HTTPException(status_code=403, detail="Only the classroom teacher can perform this action.")
        return cls, member

    if is_owner or (member is not None):
        if cls.is_archived and user.role == "student":
            raise HTTPException(status_code=403, detail="This classroom has been archived by your teacher.")
        return cls, member

    raise HTTPException(status_code=403, detail="You are not an authorized member of this classroom.")


def _enrich_resource_snapshot(
    resource_type: str,
    resource_id: str,
    viewer: User,
    db: Session,
) -> Dict[str, Any]:
    """
    Enriches shared cards with live access flags & pricing rules without
    bypassing existing credit/Razorpay protection or duplicating files.
    """
    is_priv = viewer.role in ("teacher", "inst_admin", "super_admin")
    rt = resource_type.lower()

    if rt == "study_material":
        item = db.query(StudyMaterial).filter(StudyMaterial.id == resource_id, StudyMaterial.is_deleted == False).first()
        if not item:
            return {"resource_type": rt, "resource_id": resource_id, "available": False}
        unlocked = is_priv or (not item.is_paid) or (item.credit_cost or 0) <= 0
        if not unlocked:
            unlocked = bool(
                db.query(StudyMaterialUnlock.id)
                .filter(StudyMaterialUnlock.user_id == viewer.id, StudyMaterialUnlock.material_id == item.id)
                .first()
            )
        return {
            "resource_type": rt,
            "resource_id": item.id,
            "available": bool(item.is_published or is_priv),
            "title": item.title,
            "category": item.category_display or item.category,
            "is_paid": bool(item.is_paid and (item.credit_cost or 0) > 0),
            "credit_cost": item.credit_cost or 0,
            "is_unlocked": unlocked,
            "has_docx": bool(getattr(item, "docx_url", None)),
            "pages_count": item.pages_count or 1,
            "pdf_url": f"/api/v1/study-materials/{item.id}/file?format=pdf" if unlocked else None,
            "docx_url": f"/api/v1/study-materials/{item.id}/file?format=docx" if (unlocked and getattr(item, "docx_url", None)) else None,
        }

    if rt == "question_bank_set":
        qb = db.query(QuestionBankSet).filter(QuestionBankSet.id == resource_id, QuestionBankSet.is_deleted == False).first()
        if not qb:
            return {"resource_type": rt, "resource_id": resource_id, "available": False}
        return {
            "resource_type": rt,
            "resource_id": qb.id,
            "available": bool(qb.is_published or is_priv),
            "title": qb.title,
            "category": qb.category_display,
            "total_questions": qb.total_questions,
            "difficulty": qb.difficulty,
            "is_paid": False,
            "is_unlocked": True,
            "has_docx": True,
            "pdf_url": f"/api/v1/kb/question-bank-sets/{qb.id}/file?format=pdf",
            "docx_url": f"/api/v1/kb/question-bank-sets/{qb.id}/file?format=docx",
        }

    if rt == "mock_test":
        mt = db.query(MockTest).filter(MockTest.id == resource_id, MockTest.is_deleted == False).first()
        if not mt:
            return {"resource_type": rt, "resource_id": resource_id, "available": False}
        is_free = bool(mt.is_free or ((mt.price_inr or 0) <= 0 and (mt.credit_cost or 0) <= 0))
        unlocked = is_priv or is_free
        if not unlocked:
            unlocked = bool(
                db.query(MockTestPurchase.id)
                .filter(
                    MockTestPurchase.user_id == viewer.id,
                    MockTestPurchase.mock_test_id == mt.id,
                    MockTestPurchase.status == "completed",
                )
                .first()
            )
        return {
            "resource_type": rt,
            "resource_id": mt.id,
            "available": bool((mt.status == "published" and mt.is_active) or is_priv),
            "title": mt.title,
            "category": mt.company_name or mt.category,
            "duration_minutes": mt.duration_minutes,
            "total_questions": mt.total_questions,
            "is_paid": not is_free,
            "price_inr": mt.price_inr or 0,
            "credit_cost": mt.credit_cost or 0,
            "is_unlocked": unlocked,
        }

    if rt == "exam":
        ex = db.query(Exam).filter(Exam.id == resource_id, Exam.is_deleted == False).first()
        if not ex:
            return {"resource_type": rt, "resource_id": resource_id, "available": False}
        return {
            "resource_type": rt,
            "resource_id": ex.id,
            "available": bool(ex.is_published or is_priv),
            "title": ex.name,
            "exam_code": ex.exam_code,
            "duration_minutes": ex.duration_minutes,
            "total_marks": ex.total_marks,
            "start_time": ex.start_time.isoformat() if ex.start_time else None,
            "end_time": ex.end_time.isoformat() if ex.end_time else None,
            "is_paid": bool(ex.is_paid),
            "is_unlocked": True,
        }

    return {"resource_type": rt, "resource_id": resource_id, "available": True}


def _serialize_message(
    msg: ClassroomMessage,
    viewer: User,
    db: Session,
) -> Dict[str, Any]:
    sender = msg.sender
    reactions_map: Dict[str, Dict[str, Any]] = {}
    for rx in msg.reactions:
        if rx.is_deleted:
            continue
        bucket = reactions_map.setdefault(rx.emoji, {"emoji": rx.emoji, "count": 0, "reacted_by_me": False})
        bucket["count"] += 1
        if rx.user_id == viewer.id:
            bucket["reacted_by_me"] = True

    reply_preview = None
    if msg.reply_to and not msg.reply_to.is_deleted and not msg.reply_to.moderation_hidden:
        reply_preview = {
            "id": msg.reply_to.id,
            "sender_name": msg.reply_to.sender.full_name if msg.reply_to.sender else "Member",
            "content": (msg.reply_to.content or "")[:140],
        }

    meta_obj = None
    if msg.attached_meta_json:
        try:
            meta_obj = json.loads(msg.attached_meta_json)
        except Exception:
            meta_obj = None

    resource_live = None
    if msg.attached_resource_type and msg.attached_resource_id:
        resource_live = _enrich_resource_snapshot(msg.attached_resource_type, msg.attached_resource_id, viewer, db)

    return {
        "id": msg.id,
        "classroom_id": msg.classroom_id,
        "sender_id": msg.sender_id,
        "sender_name": sender.full_name if sender else "Member",
        "sender_role": sender.role if sender else "student",
        "message_type": msg.message_type,
        "content": msg.content,
        "reply_to": reply_preview,
        "attached_resource_type": msg.attached_resource_type,
        "attached_resource_id": msg.attached_resource_id,
        "attached_meta": meta_obj,
        "resource_live": resource_live,
        "attachment_url": msg.attachment_url,
        "attachment_name": msg.attachment_name,
        "is_pinned": bool(msg.is_pinned),
        "is_edited": bool(msg.is_edited),
        "reactions": list(reactions_map.values()),
        "created_at": msg.created_at.isoformat() if msg.created_at else "",
    }


def _notify_classroom_students(
    cls: Classroom,
    title: str,
    message: str,
    notif_type: str,
    link: str,
    exclude_user_id: str,
    db: Session,
) -> int:
    active_members = (
        db.query(ClassroomMember)
        .filter(
            ClassroomMember.classroom_id == cls.id,
            ClassroomMember.is_deleted == False,
            ClassroomMember.invite_status == "active",
            ClassroomMember.user_id.isnot(None),
            ClassroomMember.user_id != exclude_user_id,
        )
        .all()
    )
    sent = 0
    for mem in active_members:
        if mem.is_muted or not mem.user_id:
            continue
        try:
            create_notification(
                db=db,
                user_id=mem.user_id,
                title=title,
                message=message,
                notification_type=notif_type,
                link=link,
            )
            sent += 1
        except Exception:
            pass
    return sent


# =============================================================================
# PYDANTIC SCHEMAS
# =============================================================================

class ClassroomCreate(BaseModel):
    name: str
    description: Optional[str] = None
    subject_name: Optional[str] = None
    department_name: Optional[str] = None
    semester_batch: Optional[str] = None
    cover_color: str = "indigo"
    directory_id: Optional[str] = None
    directory_student_ids: Optional[List[str]] = None
    chat_mode: str = "all_members"
    allow_student_attachments: bool = True


class ClassroomUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    subject_name: Optional[str] = None
    department_name: Optional[str] = None
    semester_batch: Optional[str] = None
    cover_color: Optional[str] = None
    chat_mode: Optional[str] = None
    allow_student_attachments: Optional[bool] = None
    is_archived: Optional[bool] = None


class AddDirectoryStudentsRequest(BaseModel):
    directory_id: str
    directory_student_ids: Optional[List[str]] = None  # If None -> import whole active directory!


class ManualAddMemberRequest(BaseModel):
    email: str
    name: Optional[str] = None
    roll_number: Optional[str] = None
    role_in_classroom: str = "student"


class MessageCreate(BaseModel):
    content: str
    message_type: str = "text"
    reply_to_message_id: Optional[str] = None
    attachment_url: Optional[str] = None
    attachment_name: Optional[str] = None
    attached_resource_type: Optional[str] = None
    attached_resource_id: Optional[str] = None


class MessageEdit(BaseModel):
    content: str


class ReactionToggle(BaseModel):
    emoji: str


class ReportCreate(BaseModel):
    reason: str


class ShareResourceRequest(BaseModel):
    resource_type: str  # study_material | question_bank_set | mock_test | exam
    resource_id: str
    note: Optional[str] = None
    post_to_chat: bool = True
    is_pinned: bool = False


class AnnouncementCreate(BaseModel):
    title: str
    body: str
    priority: str = "normal"  # normal | important | urgent
    is_pinned: bool = False
    linked_resource_type: Optional[str] = None
    linked_resource_id: Optional[str] = None
    post_to_chat: bool = True


class AssignmentCreate(BaseModel):
    title: str
    instructions: Optional[str] = None
    task_type: str = "study_note"  # study_note | question_bank_set | mock_test | exam | custom
    linked_resource_id: Optional[str] = None
    due_at: Optional[datetime] = None
    max_points: int = 100
    target_member_ids: Optional[List[str]] = None


class AssignmentSubmitRequest(BaseModel):
    status: str = "completed"  # pending | completed
    response_text: Optional[str] = None
    attachment_url: Optional[str] = None


class AssignmentReviewRequest(BaseModel):
    score: Optional[float] = None
    teacher_feedback: Optional[str] = None
    status: str = "reviewed"


# =============================================================================
# CLASSROOM LIST, DIRECTORY ROSTER SOURCES & CRUD
# =============================================================================

@router.get("/roster-sources")
def list_authorized_roster_sources(
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    """
    Lists Teacher's authorized Student Directories + enrolled student previews so
    teachers can create classroom groups directly from existing Student Directory records
    without duplicating directories or accessing other teachers' institutions.
    """
    directories = (
        db.query(StudentDirectory)
        .filter(
            or_(
                StudentDirectory.workspace_id == current_workspace.id,
                StudentDirectory.created_by == current_user.id,
            ),
            StudentDirectory.is_deleted == False,
            StudentDirectory.is_active == True,
        )
        .order_by(StudentDirectory.created_at.desc())
        .all()
    )
    result = []
    for d in directories:
        students = (
            db.query(DirectoryStudent)
            .filter(
                DirectoryStudent.directory_id == d.id,
                DirectoryStudent.is_deleted == False,
                DirectoryStudent.status == "active",
            )
            .order_by(DirectoryStudent.name.asc())
            .all()
        )
        result.append({
            "id": d.id,
            "name": d.name,
            "description": d.description,
            "student_count": len(students),
            "students": [
                {
                    "id": s.id,
                    "name": s.name,
                    "email": s.email,
                    "roll_number": s.roll_number,
                    "department": s.department,
                    "division": s.division,
                }
                for s in students
            ],
        })
    return result


@router.get("")
@router.get("/")
def list_my_classrooms(
    include_archived: bool = False,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Returns all Classrooms the current user teaches, participates in, or administers,
    with real member counts, unread message counts, upcoming assignment count & latest message preview.
    """
    _sync_pending_memberships(current_user, db)
    if db.query(Classroom.id).filter(Classroom.code.like("OPEN-%"), Classroom.is_deleted == False).count() == 0:
        seed_open_discussion_groups(db)

    if current_user.role == "super_admin":
        q = db.query(Classroom).filter(Classroom.is_deleted == False)
    elif current_user.role == "inst_admin" and current_user.institution_id:
        member_cls_ids = [
            m[0]
            for m in db.query(ClassroomMember.classroom_id).filter(
                ClassroomMember.user_id == current_user.id,
                ClassroomMember.is_deleted == False,
            ).all()
        ]
        q = db.query(Classroom).filter(
            Classroom.is_deleted == False,
            or_(
                Classroom.institution_id == current_user.institution_id,
                Classroom.teacher_id == current_user.id,
                Classroom.code.like("OPEN-%"),
                Classroom.id.in_(member_cls_ids) if member_cls_ids else False,
            ),
        )
    else:
        member_cls_ids = [
            m[0]
            for m in db.query(ClassroomMember.classroom_id).filter(
                ClassroomMember.user_id == current_user.id,
                ClassroomMember.is_deleted == False,
                ClassroomMember.invite_status != "removed",
            ).all()
        ]
        q = db.query(Classroom).filter(
            Classroom.is_deleted == False,
            or_(
                Classroom.teacher_id == current_user.id,
                Classroom.code.like("OPEN-%"),
                Classroom.id.in_(member_cls_ids) if member_cls_ids else False,
            ),
        )

    if not include_archived or current_user.role == "student":
        q = q.filter(Classroom.is_archived == False)

    classrooms = q.order_by(func.coalesce(Classroom.last_activity_at, Classroom.created_at).desc()).all()
    out = []
    for cls in classrooms:
        member_count = (
            db.query(ClassroomMember.id)
            .filter(
                ClassroomMember.classroom_id == cls.id,
                ClassroomMember.is_deleted == False,
                ClassroomMember.invite_status != "removed",
            )
            .count()
        )
        me = (
            db.query(ClassroomMember)
            .filter(
                ClassroomMember.classroom_id == cls.id,
                ClassroomMember.user_id == current_user.id,
                ClassroomMember.is_deleted == False,
            )
            .first()
        )
        unread_q = db.query(ClassroomMessage.id).filter(
            ClassroomMessage.classroom_id == cls.id,
            ClassroomMessage.is_deleted == False,
            ClassroomMessage.moderation_hidden == False,
            ClassroomMessage.sender_id != current_user.id,
        )
        if me and me.last_read_at:
            unread_q = unread_q.filter(ClassroomMessage.created_at > me.last_read_at)
        unread_count = unread_q.count()

        latest_msg = (
            db.query(ClassroomMessage)
            .filter(
                ClassroomMessage.classroom_id == cls.id,
                ClassroomMessage.is_deleted == False,
                ClassroomMessage.moderation_hidden == False,
            )
            .order_by(ClassroomMessage.created_at.desc())
            .first()
        )
        assignments_count = (
            db.query(ClassroomAssignment.id)
            .filter(ClassroomAssignment.classroom_id == cls.id, ClassroomAssignment.is_deleted == False)
            .count()
        )
        resources_count = (
            db.query(ClassroomResource.id)
            .filter(ClassroomResource.classroom_id == cls.id, ClassroomResource.is_deleted == False)
            .count()
        )
        out.append({
            "id": cls.id,
            "name": cls.name,
            "code": cls.code,
            "description": cls.description,
            "subject_name": cls.subject_name,
            "department_name": cls.department_name,
            "semester_batch": cls.semester_batch,
            "cover_color": cls.cover_color,
            "teacher_id": cls.teacher_id,
            "teacher_name": cls.teacher.full_name if cls.teacher else "Teacher",
            "directory_id": cls.directory_id,
            "chat_mode": cls.chat_mode,
            "allow_student_attachments": bool(cls.allow_student_attachments),
            "is_archived": bool(cls.is_archived),
            "is_manager": cls.teacher_id == current_user.id or _is_admin(current_user) or (me and me.role_in_classroom in ("teacher", "co_teacher")),
            "member_count": member_count,
            "unread_count": unread_count,
            "assignments_count": assignments_count,
            "resources_count": resources_count,
            "last_activity_at": cls.last_activity_at.isoformat() if cls.last_activity_at else (cls.created_at.isoformat() if cls.created_at else ""),
            "latest_message_preview": (latest_msg.content[:95] if latest_msg else None),
            "latest_message_sender": (latest_msg.sender.full_name if (latest_msg and latest_msg.sender) else None),
        })
    return {"classrooms": out, "total": len(out), "total_unread": sum(c["unread_count"] for c in out)}


def _import_students_into_classroom(
    cls: Classroom,
    directory: StudentDirectory,
    selected_ids: Optional[List[str]],
    db: Session,
) -> Dict[str, int]:
    q = db.query(DirectoryStudent).filter(
        DirectoryStudent.directory_id == directory.id,
        DirectoryStudent.is_deleted == False,
        DirectoryStudent.status == "active",
    )
    if selected_ids is not None:
        if not selected_ids:
            return {"added": 0, "skipped": 0, "pending_signup": 0}
        q = q.filter(DirectoryStudent.id.in_(selected_ids))

    dir_students = q.all()
    added = 0
    skipped = 0
    pending_signup = 0

    for ds in dir_students:
        email_norm = ds.email.strip().lower() if ds.email else None
        matched_user: Optional[User] = None
        if email_norm:
            matched_user = (
                db.query(User)
                .filter(
                    func.lower(User.email) == email_norm,
                    User.role == "student",
                    User.is_deleted == False,
                )
                .first()
            )
            if cls.institution_id and matched_user and matched_user.institution_id and matched_user.institution_id != cls.institution_id:
                # Never silently bridge another institution's private student if scoped!
                continue

        # Check duplicate member cleanly
        dup = None
        if matched_user:
            dup = (
                db.query(ClassroomMember)
                .filter(ClassroomMember.classroom_id == cls.id, ClassroomMember.user_id == matched_user.id)
                .first()
            )
        elif email_norm:
            dup = (
                db.query(ClassroomMember)
                .filter(ClassroomMember.classroom_id == cls.id, func.lower(ClassroomMember.member_email) == email_norm)
                .first()
            )

        if dup:
            if dup.is_deleted or dup.invite_status == "removed":
                dup.is_deleted = False
                dup.invite_status = "active" if matched_user else "pending_signup"
                dup.directory_student_id = ds.id
                added += 1
            else:
                skipped += 1
            continue

        mem = ClassroomMember(
            id=str(uuid.uuid4()),
            classroom_id=cls.id,
            user_id=matched_user.id if matched_user else None,
            directory_student_id=ds.id,
            member_name=(matched_user.full_name if matched_user else None) or ds.name,
            member_email=email_norm,
            roll_number=ds.roll_number,
            role_in_classroom="student",
            invite_status="active" if matched_user else "pending_signup",
            last_read_at=now_utc(),
        )
        db.add(mem)
        added += 1
        if not matched_user:
            pending_signup += 1

    db.commit()
    return {"added": added, "skipped": skipped, "pending_signup": pending_signup}


class JoinByCodePayload(BaseModel):
    code: str


@router.post("/join-by-code")
def join_classroom_by_code(
    payload: JoinByCodePayload,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Allows any logged-in student or teacher to join an active classroom or discussion group via its invite code."""
    norm_code = (payload.code or "").strip().upper()
    if not norm_code:
        raise HTTPException(status_code=400, detail="Classroom or group code is required.")
    cls = (
        db.query(Classroom)
        .filter(func.upper(Classroom.code) == norm_code, Classroom.is_deleted == False, Classroom.is_active == True)
        .first()
    )
    if not cls:
        raise HTTPException(status_code=404, detail="No active classroom or discussion group found with that code.")
    if cls.is_archived and current_user.role == "student":
        raise HTTPException(status_code=403, detail="This classroom is archived.")

    existing = (
        db.query(ClassroomMember)
        .filter(
            ClassroomMember.classroom_id == cls.id,
            ClassroomMember.user_id == current_user.id,
            ClassroomMember.is_deleted == False,
        )
        .first()
    )
    if existing:
        if existing.invite_status == "removed":
            raise HTTPException(status_code=403, detail="Access to this group was removed by the teacher/admin.")
        return {"joined": True, "already_member": True, "classroom_id": cls.id, "name": cls.name}

    mem = ClassroomMember(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        user_id=current_user.id,
        member_name=current_user.full_name or (current_user.email.split("@")[0] if current_user.email else "Member"),
        member_email=current_user.email,
        role_in_classroom="co_teacher" if current_user.role in ("teacher", "inst_admin", "super_admin") else "student",
        invite_status="active",
        last_read_at=now_utc(),
    )
    db.add(mem)
    db.commit()
    return {"joined": True, "already_member": False, "classroom_id": cls.id, "name": cls.name}


@router.post("", status_code=status.HTTP_201_CREATED)
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_classroom(
    payload: ClassroomCreate,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    if not payload.name or len(payload.name.strip()) < 2:
        raise HTTPException(status_code=400, detail="Classroom name must be at least 2 characters.")
    if payload.chat_mode not in ("all_members", "announcements_only", "read_only"):
        raise HTTPException(status_code=400, detail="Invalid chat_mode.")

    code = _gen_classroom_code()
    while db.query(Classroom.id).filter(Classroom.code == code).first():
        code = _gen_classroom_code()

    directory = None
    if payload.directory_id:
        directory = (
            db.query(StudentDirectory)
            .filter(
                StudentDirectory.id == payload.directory_id,
                or_(
                    StudentDirectory.workspace_id == current_workspace.id,
                    StudentDirectory.created_by == current_user.id,
                ),
                StudentDirectory.is_deleted == False,
            )
            .first()
        )
        if not directory:
            raise HTTPException(status_code=404, detail="Selected Student Directory not found in your authorized workspace.")

    cls = Classroom(
        id=str(uuid.uuid4()),
        name=payload.name.strip(),
        code=code,
        description=payload.description.strip() if payload.description else None,
        subject_name=payload.subject_name.strip() if payload.subject_name else None,
        department_name=payload.department_name.strip() if payload.department_name else None,
        semester_batch=payload.semester_batch.strip() if payload.semester_batch else None,
        cover_color=payload.cover_color or "indigo",
        workspace_id=current_workspace.id,
        institution_id=current_user.institution_id,
        teacher_id=current_user.id,
        directory_id=directory.id if directory else None,
        chat_mode=payload.chat_mode,
        allow_student_attachments=bool(payload.allow_student_attachments),
        last_activity_at=now_utc(),
    )
    db.add(cls)
    db.flush()

    # Creator is automatic active Teacher member
    teacher_mem = ClassroomMember(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        user_id=current_user.id,
        member_name=current_user.full_name,
        member_email=current_user.email.lower() if current_user.email else None,
        role_in_classroom="teacher",
        invite_status="active",
        last_read_at=now_utc(),
    )
    db.add(teacher_mem)

    welcome = ClassroomMessage(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        sender_id=current_user.id,
        message_type="system",
        content=f"Classroom '{cls.name}' created by {current_user.full_name}. Share study materials, Question Bank practice sets, mock tests, and updates here.",
    )
    db.add(welcome)
    db.commit()
    db.refresh(cls)

    import_stats = {"added": 0, "skipped": 0, "pending_signup": 0}
    if directory:
        import_stats = _import_students_into_classroom(cls, directory, payload.directory_student_ids, db)

    return {
        "success": True,
        "classroom": {
            "id": cls.id,
            "name": cls.name,
            "code": cls.code,
            "subject_name": cls.subject_name,
            "department_name": cls.department_name,
            "semester_batch": cls.semester_batch,
            "chat_mode": cls.chat_mode,
        },
        "imported_students": import_stats,
    }


@router.get("/{classroom_id}")
def get_classroom_detail(
    classroom_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, me = _get_authorized_classroom(classroom_id, current_user, db)
    if me:
        me.last_read_at = now_utc()
        db.commit()

    members_rows = (
        db.query(ClassroomMember)
        .filter(
            ClassroomMember.classroom_id == cls.id,
            ClassroomMember.is_deleted == False,
            ClassroomMember.invite_status != "removed",
        )
        .order_by(ClassroomMember.role_in_classroom.desc(), ClassroomMember.member_name.asc())
        .all()
    )
    return {
        "id": cls.id,
        "name": cls.name,
        "code": cls.code,
        "description": cls.description,
        "subject_name": cls.subject_name,
        "department_name": cls.department_name,
        "semester_batch": cls.semester_batch,
        "cover_color": cls.cover_color,
        "teacher_id": cls.teacher_id,
        "teacher_name": cls.teacher.full_name if cls.teacher else "Teacher",
        "directory_id": cls.directory_id,
        "chat_mode": cls.chat_mode,
        "allow_student_attachments": bool(cls.allow_student_attachments),
        "is_archived": bool(cls.is_archived),
        "is_manager": cls.teacher_id == current_user.id or _is_admin(current_user) or (me and me.role_in_classroom in ("teacher", "co_teacher")),
        "member_count": len(members_rows),
        "members": [
            {
                "id": m.id,
                "user_id": m.user_id,
                "name": m.member_name,
                "email": m.member_email,
                "roll_number": m.roll_number,
                "role_in_classroom": m.role_in_classroom,
                "invite_status": m.invite_status,
                "is_muted": bool(m.is_muted),
            }
            for m in members_rows
        ],
    }


@router.patch("/{classroom_id}")
def update_classroom_settings(
    classroom_id: str,
    payload: ClassroomUpdate,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    updates = payload.model_dump(exclude_unset=True)
    if "chat_mode" in updates and updates["chat_mode"] not in ("all_members", "announcements_only", "read_only"):
        raise HTTPException(status_code=400, detail="Invalid chat_mode.")
    for k, v in updates.items():
        setattr(cls, k, v)
    db.commit()
    return {"success": True, "id": cls.id, "chat_mode": cls.chat_mode, "is_archived": cls.is_archived, "allow_student_attachments": cls.allow_student_attachments}


@router.post("/{classroom_id}/members/import-directory")
def import_students_from_directory(
    classroom_id: str,
    payload: AddDirectoryStudentsRequest,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    directory = (
        db.query(StudentDirectory)
        .filter(
            StudentDirectory.id == payload.directory_id,
            or_(
                StudentDirectory.workspace_id == current_workspace.id,
                StudentDirectory.created_by == current_user.id,
            ),
            StudentDirectory.is_deleted == False,
        )
        .first()
    )
    if not directory:
        raise HTTPException(status_code=404, detail="Authorized Student Directory not found.")
    stats = _import_students_into_classroom(cls, directory, payload.directory_student_ids, db)
    return {"success": True, **stats}


@router.post("/{classroom_id}/members/manual")
def add_member_manually(
    classroom_id: str,
    payload: ManualAddMemberRequest,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    email_norm = payload.email.strip().lower()
    if not email_norm or "@" not in email_norm:
        raise HTTPException(status_code=400, detail="Valid student email is required.")

    role_req = payload.role_in_classroom if payload.role_in_classroom in ("student", "co_teacher") else "student"
    user_role_lookup = "teacher" if role_req == "co_teacher" else "student"
    matched = (
        db.query(User)
        .filter(func.lower(User.email) == email_norm, User.role == user_role_lookup, User.is_deleted == False)
        .first()
    )
    existing = (
        db.query(ClassroomMember)
        .filter(
            ClassroomMember.classroom_id == cls.id,
            or_(
                func.lower(ClassroomMember.member_email) == email_norm,
                ClassroomMember.user_id == (matched.id if matched else "__none__"),
            ),
        )
        .first()
    )
    if existing and not existing.is_deleted and existing.invite_status != "removed":
        raise HTTPException(status_code=409, detail="This user is already a member of the classroom.")

    if existing:
        existing.is_deleted = False
        existing.invite_status = "active" if matched else "pending_signup"
        existing.user_id = matched.id if matched else existing.user_id
        existing.role_in_classroom = role_req
        existing.member_name = (matched.full_name if matched else None) or payload.name or email_norm.split("@")[0]
        db.commit()
        return {"success": True, "member_id": existing.id, "invite_status": existing.invite_status}

    mem = ClassroomMember(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        user_id=matched.id if matched else None,
        member_name=(matched.full_name if matched else None) or payload.name or email_norm.split("@")[0],
        member_email=email_norm,
        roll_number=payload.roll_number,
        role_in_classroom=role_req,
        invite_status="active" if matched else "pending_signup",
        last_read_at=now_utc(),
    )
    db.add(mem)
    db.commit()
    return {"success": True, "member_id": mem.id, "invite_status": mem.invite_status}


@router.delete("/{classroom_id}/members/{member_id}")
def remove_classroom_member(
    classroom_id: str,
    member_id: str,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    """Removes student/member cleanly from classroom ONLY — preserves user account & exam history."""
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    mem = (
        db.query(ClassroomMember)
        .filter(ClassroomMember.id == member_id, ClassroomMember.classroom_id == cls.id, ClassroomMember.is_deleted == False)
        .first()
    )
    if not mem:
        raise HTTPException(status_code=404, detail="Classroom member not found.")
    if mem.user_id == cls.teacher_id:
        raise HTTPException(status_code=400, detail="Cannot remove primary classroom owner.")
    mem.invite_status = "removed"
    mem.is_deleted = True
    db.commit()
    return {"success": True, "removed_member_id": mem.id}


@router.post("/{classroom_id}/read")
def mark_classroom_read(
    classroom_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, me = _get_authorized_classroom(classroom_id, current_user, db)
    if me:
        me.last_read_at = now_utc()
        db.commit()
    return {"success": True, "classroom_id": cls.id}


# =============================================================================
# GROUP CHAT MESSAGES + ATTACHMENTS + WEBSOCKET STREAM
# =============================================================================

@router.get("/{classroom_id}/messages")
def list_classroom_messages(
    classroom_id: str,
    search: Optional[str] = None,
    pinned_only: bool = False,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, me = _get_authorized_classroom(classroom_id, current_user, db)
    if me and offset == 0 and not search:
        me.last_read_at = now_utc()
        db.commit()

    q = db.query(ClassroomMessage).filter(
        ClassroomMessage.classroom_id == cls.id,
        ClassroomMessage.is_deleted == False,
        ClassroomMessage.moderation_hidden == False,
    )
    if pinned_only:
        q = q.filter(ClassroomMessage.is_pinned == True)
    if search and search.strip():
        q = q.filter(ClassroomMessage.content.ilike(f"%{search.strip()}%"))

    total = q.count()
    # Fetch latest window ordered chronologically oldest -> newest within page
    rows = q.order_by(ClassroomMessage.created_at.desc()).offset(offset).limit(limit).all()
    rows.reverse()
    return {
        "total": total,
        "messages": [_serialize_message(m, current_user, db) for m in rows],
    }


@router.post("/{classroom_id}/attachments/upload")
async def upload_classroom_attachment(
    classroom_id: str,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    is_mgr = cls.teacher_id == current_user.id or _is_admin(current_user)
    if cls.chat_mode == "read_only" and not is_mgr:
        raise HTTPException(status_code=403, detail="Classroom is read-only.")
    if current_user.role == "student":
        if cls.chat_mode == "announcements_only":
            raise HTTPException(status_code=403, detail="Announcements-only mode blocks student uploads.")
        if not cls.allow_student_attachments:
            raise HTTPException(status_code=403, detail="Student file uploads are disabled in this classroom.")

    raw_name = os.path.basename((file.filename or "attachment").strip())
    ext = os.path.splitext(raw_name)[1].lower()
    if ext not in ALLOWED_CHAT_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Unsupported file format '{ext}'.")
    content_bytes = await file.read()
    if not content_bytes or len(content_bytes) > MAX_CHAT_ATTACHMENT_BYTES:
        raise HTTPException(status_code=400, detail="Attachment must be non-empty and under 15 MB.")

    safe_stem = "".join(c for c in os.path.splitext(raw_name)[0] if c.isalnum() or c in ("-", "_"))[:40] or "file"
    disk_name = f"{cls.id[:8]}_{uuid.uuid4().hex[:8]}_{safe_stem}{ext}"
    (_classroom_upload_dir() / disk_name).write_bytes(content_bytes)

    return {
        "success": True,
        "attachment_url": f"/api/v1/classrooms/{cls.id}/attachments/{disk_name}",
        "attachment_name": raw_name,
        "size_bytes": len(content_bytes),
    }


@router.get("/{classroom_id}/attachments/{filename}")
def get_classroom_attachment(
    classroom_id: str,
    filename: str,
    request: Request,
    token: Optional[str] = Query(None),
    download: bool = Query(False),
    db: Session = Depends(get_db),
):
    # Support token query / cookie / header cleanly
    auth_header = request.headers.get("Authorization") or ""
    raw = auth_header.split(" ", 1)[1].strip() if auth_header.startswith("Bearer ") else (token or request.cookies.get("token"))
    if not raw:
        raise HTTPException(status_code=401, detail="Authentication required.")
    try:
        payload = jwt.decode(raw, settings.SECRET_KEY, algorithms=["HS256"], options={"verify_exp": False})
        uid = payload.get("sub")
        user = db.query(User).filter(User.id == uid, User.is_deleted == False).first()
    except Exception:
        user = None
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials.")

    _get_authorized_classroom(classroom_id, user, db)
    clean_file = os.path.basename(filename)
    disk_dir = _classroom_upload_dir().resolve()
    target = (disk_dir / clean_file).resolve()
    try:
        target.relative_to(disk_dir)
    except ValueError:
        raise HTTPException(status_code=403, detail="Invalid attachment path.")
    if not target.is_file():
        raise HTTPException(status_code=404, detail="Attachment not found.")

    mtype, _ = mimetypes.guess_type(str(target))
    disp = "attachment" if download else "inline"
    return FileResponse(path=str(target), media_type=mtype or "application/octet-stream", headers={"Content-Disposition": f'{disp}; filename="{clean_file}"'})


@router.post("/{classroom_id}/messages", status_code=status.HTTP_201_CREATED)
async def post_classroom_message(
    classroom_id: str,
    payload: MessageCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, me = _get_authorized_classroom(classroom_id, current_user, db)
    is_mgr = cls.teacher_id == current_user.id or _is_admin(current_user) or (me and me.role_in_classroom in ("teacher", "co_teacher"))

    if cls.chat_mode == "read_only" and not _is_admin(current_user):
        raise HTTPException(status_code=403, detail="This classroom is read-only.")
    if cls.chat_mode == "announcements_only" and not is_mgr:
        raise HTTPException(status_code=403, detail="Only teachers can post in Announcements-Only mode.")
    if payload.attachment_url and not is_mgr and not cls.allow_student_attachments:
        raise HTTPException(status_code=403, detail="Student attachments are disabled in this classroom.")
    if not payload.content.strip() and not payload.attachment_url and not payload.attached_resource_id:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    msg = ClassroomMessage(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        sender_id=current_user.id,
        message_type=payload.message_type or "text",
        content=(payload.content or "").strip(),
        reply_to_message_id=payload.reply_to_message_id,
        attachment_url=payload.attachment_url,
        attachment_name=payload.attachment_name,
        attached_resource_type=payload.attached_resource_type,
        attached_resource_id=payload.attached_resource_id,
    )
    cls.last_activity_at = now_utc()
    if me:
        me.last_read_at = now_utc()
    db.add(msg)
    db.commit()
    db.refresh(msg)

    serialized = _serialize_message(msg, current_user, db)
    await ws_manager.broadcast(cls.id, "new_message", serialized)
    return {"success": True, "message": serialized}


@router.patch("/{classroom_id}/messages/{message_id}")
async def edit_classroom_message(
    classroom_id: str,
    message_id: str,
    payload: MessageEdit,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    msg = db.query(ClassroomMessage).filter(ClassroomMessage.id == message_id, ClassroomMessage.classroom_id == cls.id, ClassroomMessage.is_deleted == False).first()
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    if msg.sender_id != current_user.id and not _is_admin(current_user):
        raise HTTPException(status_code=403, detail="You can only edit your own messages.")
    msg.content = payload.content.strip()
    msg.is_edited = True
    msg.edited_at = now_utc()
    db.commit()
    serialized = _serialize_message(msg, current_user, db)
    await ws_manager.broadcast(cls.id, "update_message", serialized)
    return {"success": True, "message": serialized}


@router.delete("/{classroom_id}/messages/{message_id}")
async def delete_classroom_message(
    classroom_id: str,
    message_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, me = _get_authorized_classroom(classroom_id, current_user, db)
    is_mgr = cls.teacher_id == current_user.id or _is_admin(current_user) or (me and me.role_in_classroom in ("teacher", "co_teacher"))
    msg = db.query(ClassroomMessage).filter(ClassroomMessage.id == message_id, ClassroomMessage.classroom_id == cls.id, ClassroomMessage.is_deleted == False).first()
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    if msg.sender_id != current_user.id and not is_mgr:
        raise HTTPException(status_code=403, detail="Only the sender, teacher, or admin can delete this message.")
    msg.is_deleted = True
    db.commit()
    await ws_manager.broadcast(cls.id, "delete_message", {"id": msg.id, "classroom_id": cls.id})
    return {"success": True, "deleted_id": msg.id}


@router.post("/{classroom_id}/messages/{message_id}/pin")
async def pin_classroom_message(
    classroom_id: str,
    message_id: str,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    msg = db.query(ClassroomMessage).filter(ClassroomMessage.id == message_id, ClassroomMessage.classroom_id == cls.id, ClassroomMessage.is_deleted == False).first()
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    msg.is_pinned = not bool(msg.is_pinned)
    db.commit()
    serialized = _serialize_message(msg, current_user, db)
    await ws_manager.broadcast(cls.id, "update_message", serialized)
    return {"success": True, "is_pinned": msg.is_pinned}


@router.post("/{classroom_id}/messages/{message_id}/react")
async def react_to_classroom_message(
    classroom_id: str,
    message_id: str,
    payload: ReactionToggle,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    msg = db.query(ClassroomMessage).filter(ClassroomMessage.id == message_id, ClassroomMessage.classroom_id == cls.id, ClassroomMessage.is_deleted == False).first()
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    emoji = payload.emoji.strip()[:16]
    existing = (
        db.query(ClassroomMessageReaction)
        .filter(ClassroomMessageReaction.message_id == msg.id, ClassroomMessageReaction.user_id == current_user.id, ClassroomMessageReaction.emoji == emoji)
        .first()
    )
    if existing:
        existing.is_deleted = not bool(existing.is_deleted)
    else:
        db.add(ClassroomMessageReaction(id=str(uuid.uuid4()), message_id=msg.id, user_id=current_user.id, emoji=emoji))
    db.commit()
    db.refresh(msg)
    serialized = _serialize_message(msg, current_user, db)
    await ws_manager.broadcast(cls.id, "update_message", serialized)
    return {"success": True, "reactions": serialized["reactions"]}


@router.post("/{classroom_id}/messages/{message_id}/report")
def report_classroom_message(
    classroom_id: str,
    message_id: str,
    payload: ReportCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    msg = db.query(ClassroomMessage).filter(ClassroomMessage.id == message_id, ClassroomMessage.classroom_id == cls.id, ClassroomMessage.is_deleted == False).first()
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found.")
    report = ClassroomMessageReport(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        message_id=msg.id,
        reporter_id=current_user.id,
        reason=(payload.reason or "Inappropriate content").strip(),
    )
    db.add(report)
    db.commit()
    return {"success": True, "report_id": report.id}


@router.websocket("/{classroom_id}/ws")
async def classroom_websocket_endpoint(
    websocket: WebSocket,
    classroom_id: str,
    token: Optional[str] = Query(None),
):
    """Real-time authenticated Classroom WebSocket with safe short-lived DB check before socket loop."""
    if not token:
        await websocket.close(code=1008)
        return
    db = SessionLocal()
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"], options={"verify_exp": False})
        uid = payload.get("sub")
        user = db.query(User).filter(User.id == uid, User.is_deleted == False).first() if uid else None
        if not user:
            await websocket.close(code=1008)
            return
        _get_authorized_classroom(classroom_id, user, db)
        user_id = user.id
    except Exception:
        await websocket.close(code=1008)
        return
    finally:
        db.close()

    await ws_manager.connect(classroom_id, user_id, websocket)
    try:
        while True:
            txt = await websocket.receive_text()
            if txt == "ping":
                await websocket.send_text('{"event":"pong"}')
    except WebSocketDisconnect:
        ws_manager.disconnect(classroom_id, websocket)
    except Exception:
        ws_manager.disconnect(classroom_id, websocket)


# =============================================================================
# SHARED PLATFORM RESOURCES (STUDY NOTES, QB SETS, MOCK TESTS, EXAMS)
# =============================================================================

@router.get("/{classroom_id}/resources")
def list_classroom_resources(
    classroom_id: str,
    resource_type: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    q = db.query(ClassroomResource).filter(ClassroomResource.classroom_id == cls.id, ClassroomResource.is_deleted == False)
    if resource_type and resource_type.lower() != "all":
        q = q.filter(ClassroomResource.resource_type == resource_type.lower())
    items = q.order_by(ClassroomResource.is_pinned.desc(), ClassroomResource.created_at.desc()).all()
    return [
        {
            "id": r.id,
            "resource_type": r.resource_type,
            "resource_id": r.resource_id,
            "title": r.title_snapshot,
            "subtitle": r.subtitle_snapshot,
            "note": r.note,
            "is_pinned": bool(r.is_pinned),
            "shared_by_name": r.shared_by.full_name if r.shared_by else "Teacher",
            "created_at": r.created_at.isoformat() if r.created_at else "",
            "live": _enrich_resource_snapshot(r.resource_type, r.resource_id, current_user, db),
        }
        for r in items
    ]


@router.post("/{classroom_id}/resources/share", status_code=status.HTTP_201_CREATED)
async def share_platform_resource_to_classroom(
    classroom_id: str,
    payload: ShareResourceRequest,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    """
    Teachers directly share any existing Study Material, Question Bank Set, Mock Test,
    or Published Assessment/Exam into a Classroom Group with an interactive card in chat!
    """
    cls, me = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    snap = _enrich_resource_snapshot(payload.resource_type, payload.resource_id, current_user, db)
    if not snap.get("available"):
        raise HTTPException(status_code=404, detail="Selected resource was not found or is unpublished.")

    subtitle = snap.get("category") or snap.get("exam_code") or payload.resource_type.replace("_", " ").title()
    res_row = ClassroomResource(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        shared_by_id=current_user.id,
        resource_type=payload.resource_type.lower(),
        resource_id=payload.resource_id,
        title_snapshot=snap.get("title") or "Learning Resource",
        subtitle_snapshot=subtitle,
        note=payload.note.strip() if payload.note else None,
        file_url=snap.get("pdf_url"),
        is_pinned=bool(payload.is_pinned),
    )
    db.add(res_row)
    cls.last_activity_at = now_utc()
    if me:
        me.last_read_at = now_utc()

    msg_serialized = None
    if payload.post_to_chat:
        msg = ClassroomMessage(
            id=str(uuid.uuid4()),
            classroom_id=cls.id,
            sender_id=current_user.id,
            message_type="resource_card",
            content=(payload.note or f"Shared {subtitle}: {res_row.title_snapshot}").strip(),
            attached_resource_type=res_row.resource_type,
            attached_resource_id=res_row.resource_id,
            attached_meta_json=json.dumps(snap, ensure_ascii=False),
            is_pinned=bool(payload.is_pinned),
        )
        db.add(msg)
        db.commit()
        db.refresh(msg)
        msg_serialized = _serialize_message(msg, current_user, db)
        await ws_manager.broadcast(cls.id, "new_message", msg_serialized)
    else:
        db.commit()

    return {"success": True, "resource_id": res_row.id, "chat_message": msg_serialized}


# =============================================================================
# ANNOUNCEMENTS & ASSIGNMENTS
# =============================================================================

@router.get("/{classroom_id}/announcements")
def list_classroom_announcements(
    classroom_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    rows = (
        db.query(ClassroomAnnouncement)
        .filter(ClassroomAnnouncement.classroom_id == cls.id, ClassroomAnnouncement.is_deleted == False)
        .order_by(ClassroomAnnouncement.is_pinned.desc(), ClassroomAnnouncement.created_at.desc())
        .all()
    )
    return [
        {
            "id": a.id,
            "title": a.title,
            "body": a.body,
            "priority": a.priority,
            "is_pinned": bool(a.is_pinned),
            "author_name": a.author.full_name if a.author else "Teacher",
            "linked_resource": (
                _enrich_resource_snapshot(a.linked_resource_type, a.linked_resource_id, current_user, db)
                if (a.linked_resource_type and a.linked_resource_id)
                else None
            ),
            "created_at": a.created_at.isoformat() if a.created_at else "",
        }
        for a in rows
    ]


@router.post("/{classroom_id}/announcements", status_code=status.HTTP_201_CREATED)
async def create_classroom_announcement(
    classroom_id: str,
    payload: AnnouncementCreate,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    ann = ClassroomAnnouncement(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        author_id=current_user.id,
        title=payload.title.strip(),
        body=payload.body.strip(),
        priority=payload.priority if payload.priority in ("normal", "important", "urgent") else "normal",
        is_pinned=bool(payload.is_pinned),
        linked_resource_type=payload.linked_resource_type,
        linked_resource_id=payload.linked_resource_id,
    )
    db.add(ann)
    cls.last_activity_at = now_utc()
    db.flush()

    if payload.post_to_chat:
        msg = ClassroomMessage(
            id=str(uuid.uuid4()),
            classroom_id=cls.id,
            sender_id=current_user.id,
            message_type="announcement_card",
            content=f"{ann.title}\n{ann.body}",
            attached_resource_type=payload.linked_resource_type,
            attached_resource_id=payload.linked_resource_id,
            attached_meta_json=json.dumps({"announcement_id": ann.id, "priority": ann.priority}, ensure_ascii=False),
            is_pinned=bool(ann.is_pinned),
        )
        db.add(msg)
        db.commit()
        db.refresh(msg)
        await ws_manager.broadcast(cls.id, "new_message", _serialize_message(msg, current_user, db))
    else:
        db.commit()

    _notify_classroom_students(
        cls=cls,
        title=f"[{cls.name}] {ann.title}",
        message=ann.body[:180],
        notif_type="announcement",
        link=f"/dashboard/classrooms?id={cls.id}&tab=announcements",
        exclude_user_id=current_user.id,
        db=db,
    )
    return {"success": True, "announcement_id": ann.id}


@router.get("/{classroom_id}/assignments")
def list_classroom_assignments(
    classroom_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, me = _get_authorized_classroom(classroom_id, current_user, db)
    is_mgr = cls.teacher_id == current_user.id or _is_admin(current_user) or (me and me.role_in_classroom in ("teacher", "co_teacher"))

    rows = (
        db.query(ClassroomAssignment)
        .filter(ClassroomAssignment.classroom_id == cls.id, ClassroomAssignment.is_deleted == False)
        .order_by(ClassroomAssignment.created_at.desc())
        .all()
    )
    total_students = (
        db.query(ClassroomMember.id)
        .filter(
            ClassroomMember.classroom_id == cls.id,
            ClassroomMember.role_in_classroom == "student",
            ClassroomMember.is_deleted == False,
            ClassroomMember.invite_status == "active",
        )
        .count()
    )

    out = []
    for asg in rows:
        if asg.target_member_ids_json and not is_mgr:
            try:
                allowed_ids = json.loads(asg.target_member_ids_json)
                if allowed_ids and (not me or me.id not in allowed_ids):
                    continue
            except Exception:
                pass

        my_sub = (
            db.query(ClassroomAssignmentSubmission)
            .filter(ClassroomAssignmentSubmission.assignment_id == asg.id, ClassroomAssignmentSubmission.student_user_id == current_user.id, ClassroomAssignmentSubmission.is_deleted == False)
            .first()
        )
        completed_count = (
            db.query(ClassroomAssignmentSubmission.id)
            .filter(ClassroomAssignmentSubmission.assignment_id == asg.id, ClassroomAssignmentSubmission.is_deleted == False)
            .count()
        )
        res_type_norm = "study_material" if asg.task_type == "study_note" else asg.task_type
        linked_live = (
            _enrich_resource_snapshot(res_type_norm, asg.linked_resource_id, current_user, db)
            if (asg.linked_resource_id and res_type_norm in ("study_material", "question_bank_set", "mock_test", "exam"))
            else None
        )
        out.append({
            "id": asg.id,
            "title": asg.title,
            "instructions": asg.instructions,
            "task_type": asg.task_type,
            "linked_resource_id": asg.linked_resource_id,
            "linked_resource": linked_live,
            "due_at": asg.due_at.isoformat() if asg.due_at else None,
            "max_points": asg.max_points,
            "completed_count": completed_count,
            "total_students": total_students,
            "my_submission": (
                {
                    "id": my_sub.id,
                    "status": my_sub.status,
                    "response_text": my_sub.response_text,
                    "score": my_sub.score,
                    "teacher_feedback": my_sub.teacher_feedback,
                    "submitted_at": my_sub.submitted_at.isoformat() if my_sub.submitted_at else None,
                }
                if my_sub
                else None
            ),
            "created_at": asg.created_at.isoformat() if asg.created_at else "",
        })
    return out


@router.post("/{classroom_id}/assignments", status_code=status.HTTP_201_CREATED)
async def create_classroom_assignment(
    classroom_id: str,
    payload: AssignmentCreate,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    asg = ClassroomAssignment(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        created_by_id=current_user.id,
        title=payload.title.strip(),
        instructions=payload.instructions.strip() if payload.instructions else None,
        task_type=payload.task_type,
        linked_resource_id=payload.linked_resource_id,
        due_at=payload.due_at,
        max_points=payload.max_points,
        target_member_ids_json=json.dumps(payload.target_member_ids) if payload.target_member_ids else None,
    )
    db.add(asg)
    cls.last_activity_at = now_utc()
    db.flush()

    res_type = "study_material" if payload.task_type == "study_note" else payload.task_type
    msg = ClassroomMessage(
        id=str(uuid.uuid4()),
        classroom_id=cls.id,
        sender_id=current_user.id,
        message_type="assignment_card",
        content=f"New Assignment: {asg.title}",
        attached_resource_type=res_type if payload.linked_resource_id else None,
        attached_resource_id=payload.linked_resource_id,
        attached_meta_json=json.dumps({
            "assignment_id": asg.id,
            "due_at": asg.due_at.isoformat() if asg.due_at else None,
            "task_type": asg.task_type,
        }, ensure_ascii=False),
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    await ws_manager.broadcast(cls.id, "new_message", _serialize_message(msg, current_user, db))

    _notify_classroom_students(
        cls=cls,
        title=f"[{cls.name}] New Task: {asg.title}",
        message=asg.instructions[:160] if asg.instructions else "Check your Classroom Assignments tab.",
        notif_type="reminder",
        link=f"/dashboard/classrooms?id={cls.id}&tab=assignments",
        exclude_user_id=current_user.id,
        db=db,
    )
    return {"success": True, "assignment_id": asg.id}


@router.post("/{classroom_id}/assignments/{assignment_id}/submit")
def submit_classroom_assignment(
    classroom_id: str,
    assignment_id: str,
    payload: AssignmentSubmitRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db)
    asg = db.query(ClassroomAssignment).filter(ClassroomAssignment.id == assignment_id, ClassroomAssignment.classroom_id == cls.id, ClassroomAssignment.is_deleted == False).first()
    if not asg:
        raise HTTPException(status_code=404, detail="Assignment not found.")

    sub = (
        db.query(ClassroomAssignmentSubmission)
        .filter(ClassroomAssignmentSubmission.assignment_id == asg.id, ClassroomAssignmentSubmission.student_user_id == current_user.id)
        .first()
    )
    if sub:
        sub.status = payload.status or "completed"
        sub.response_text = payload.response_text
        sub.attachment_url = payload.attachment_url
        sub.submitted_at = now_utc()
        sub.is_deleted = False
    else:
        sub = ClassroomAssignmentSubmission(
            id=str(uuid.uuid4()),
            assignment_id=asg.id,
            student_user_id=current_user.id,
            status=payload.status or "completed",
            response_text=payload.response_text,
            attachment_url=payload.attachment_url,
            submitted_at=now_utc(),
        )
        db.add(sub)
    db.commit()
    return {"success": True, "submission_id": sub.id, "status": sub.status}


@router.get("/{classroom_id}/assignments/{assignment_id}/submissions")
def list_assignment_submissions(
    classroom_id: str,
    assignment_id: str,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    cls, _ = _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    subs = (
        db.query(ClassroomAssignmentSubmission)
        .filter(ClassroomAssignmentSubmission.assignment_id == assignment_id, ClassroomAssignmentSubmission.is_deleted == False)
        .order_by(ClassroomAssignmentSubmission.submitted_at.desc())
        .all()
    )
    return [
        {
            "id": s.id,
            "student_user_id": s.student_user_id,
            "student_name": s.student.full_name if s.student else "Student",
            "student_email": s.student.email if s.student else "",
            "status": s.status,
            "response_text": s.response_text,
            "attachment_url": s.attachment_url,
            "score": s.score,
            "teacher_feedback": s.teacher_feedback,
            "submitted_at": s.submitted_at.isoformat() if s.submitted_at else None,
        }
        for s in subs
    ]


@router.post("/{classroom_id}/assignments/{assignment_id}/submissions/{submission_id}/review")
def review_assignment_submission(
    classroom_id: str,
    assignment_id: str,
    submission_id: str,
    payload: AssignmentReviewRequest,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    _get_authorized_classroom(classroom_id, current_user, db, require_manager=True)
    sub = (
        db.query(ClassroomAssignmentSubmission)
        .filter(ClassroomAssignmentSubmission.id == submission_id, ClassroomAssignmentSubmission.assignment_id == assignment_id, ClassroomAssignmentSubmission.is_deleted == False)
        .first()
    )
    if not sub:
        raise HTTPException(status_code=404, detail="Submission not found.")
    sub.score = payload.score
    sub.teacher_feedback = payload.teacher_feedback
    sub.status = payload.status or "reviewed"
    db.commit()
    return {"success": True, "submission_id": sub.id, "status": sub.status, "score": sub.score}


# =============================================================================
# GLOBAL CROSS-CLASSROOM FEEDS & ADMIN MODERATION
# =============================================================================

@router.get("/feeds/announcements")
def global_my_announcements(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Returns aggregated announcements across all classrooms the user participates in."""
    cls_resp = list_my_classrooms(include_archived=False, current_user=current_user, db=db)
    cls_map = {c["id"]: c for c in cls_resp["classrooms"]}
    if not cls_map:
        return []
    rows = (
        db.query(ClassroomAnnouncement)
        .filter(
            ClassroomAnnouncement.classroom_id.in_(list(cls_map.keys())),
            ClassroomAnnouncement.is_deleted == False,
        )
        .order_by(ClassroomAnnouncement.created_at.desc())
        .limit(80)
        .all()
    )
    return [
        {
            "id": a.id,
            "classroom_id": a.classroom_id,
            "classroom_name": cls_map[a.classroom_id]["name"],
            "title": a.title,
            "body": a.body,
            "priority": a.priority,
            "is_pinned": bool(a.is_pinned),
            "author_name": a.author.full_name if a.author else "Teacher",
            "created_at": a.created_at.isoformat() if a.created_at else "",
        }
        for a in rows
    ]


@router.get("/feeds/assignments")
def global_my_assignments(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Returns aggregated assignments across all user's active classrooms."""
    cls_resp = list_my_classrooms(include_archived=False, current_user=current_user, db=db)
    out = []
    for c in cls_resp["classrooms"]:
        items = list_classroom_assignments(c["id"], current_user=current_user, db=db)
        for item in items:
            out.append({**item, "classroom_id": c["id"], "classroom_name": c["name"]})
    out.sort(key=lambda x: x.get("created_at") or "", reverse=True)
    return out


@router.get("/admin/overview")
def admin_classrooms_moderation_overview(
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    if not _is_admin(current_user):
        raise HTTPException(status_code=403, detail="Admin permissions required.")
    cls_q = db.query(Classroom).filter(Classroom.is_deleted == False)
    if current_user.role == "inst_admin" and current_user.institution_id:
        cls_q = cls_q.filter(Classroom.institution_id == current_user.institution_id)
    classrooms = cls_q.order_by(Classroom.created_at.desc()).all()

    reports = (
        db.query(ClassroomMessageReport)
        .filter(ClassroomMessageReport.status == "open")
        .order_by(ClassroomMessageReport.created_at.desc())
        .limit(100)
        .all()
    )
    upload_bytes = sum(f.stat().st_size for f in _classroom_upload_dir().glob("*") if f.is_file())
    return {
        "total_classrooms": len(classrooms),
        "active_classrooms": sum(1 for c in classrooms if not c.is_archived),
        "archived_classrooms": sum(1 for c in classrooms if c.is_archived),
        "total_messages": db.query(ClassroomMessage.id).filter(ClassroomMessage.is_deleted == False).count(),
        "open_reports_count": len(reports),
        "storage_mb": round(upload_bytes / (1024 * 1024), 2),
        "open_reports": [
            {
                "id": r.id,
                "classroom_id": r.classroom_id,
                "message_id": r.message_id,
                "reason": r.reason,
                "status": r.status,
                "created_at": r.created_at.isoformat() if r.created_at else "",
            }
            for r in reports
        ],
    }


@router.post("/admin/reports/{report_id}/resolve")
def resolve_classroom_report(
    report_id: str,
    hide_message: bool = True,
    note: Optional[str] = None,
    current_user: User = Depends(teacher_or_admin),
    db: Session = Depends(get_db),
):
    if not _is_admin(current_user):
        raise HTTPException(status_code=403, detail="Admin permissions required.")
    rep = db.query(ClassroomMessageReport).filter(ClassroomMessageReport.id == report_id).first()
    if not rep:
        raise HTTPException(status_code=404, detail="Report not found.")
    if hide_message:
        msg = db.query(ClassroomMessage).filter(ClassroomMessage.id == rep.message_id).first()
        if msg:
            msg.moderation_hidden = True
    rep.status = "resolved" if hide_message else "dismissed"
    rep.reviewed_by_id = current_user.id
    rep.resolution_note = note
    db.commit()
    return {"success": True, "status": rep.status}
