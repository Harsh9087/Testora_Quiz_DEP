import os
import hashlib
import json
import mimetypes
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, Query, Request
from fastapi.responses import FileResponse
from jose import jwt
from pydantic import BaseModel
from sqlalchemy import func, or_
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from app.database import get_db
from app.models.user import User
from app.models.document import Document, DocumentChunk
from app.models.exam import Exam
from app.models.question import Question, QuestionBankSet
from app.models.institution import Subject
from app.schemas.kb import (
    DocumentResponse, SearchQuery, SearchResultItem, QuestionResponse, 
    AIQuestionGenConfig, QuestionCreate, BatchApproveRequest, RefineQuestionRequest
)
from app.services.rag_service import RAGService
from app.services.ai_service import AIService
from app.services.storage_service import storage_service
from app.utils.security import RoleChecker, get_current_user, get_optional_current_user
from app.utils.rate_limiter import rate_limit_dependency
from app.config import settings

from app.models.workspace import Workspace
from app.services.workspace_service import get_current_workspace

router = APIRouter(prefix="/kb", tags=["knowledge_base"])
teacher_required = RoleChecker(["teacher", "inst_admin", "super_admin"])

rag_service = RAGService()
ai_service = AIService()

@router.post("/upload", response_model=DocumentResponse, dependencies=[Depends(rate_limit_dependency(max_requests=10, window_seconds=60))])
@router.post("/documents", response_model=DocumentResponse, dependencies=[Depends(rate_limit_dependency(max_requests=10, window_seconds=60))])
def upload_document(
    file: UploadFile = File(...),
    subject_id: str = Form(...),
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Uploads a learning document, extracts text (PDF, Word, Slides, Image with OCR),
    chunks it, indexes it using Gemini Embeddings, and stores it in the local index.
    """
    from app.models.institution import get_or_create_subject
    get_or_create_subject(db, subject_id)
    
    file_bytes = file.file.read()
    file_hash = hashlib.sha256(file_bytes).hexdigest()
    
    # Check duplicate hash within the active workspace (both active and deleted)
    existing = db.query(Document).filter(
        Document.file_hash == file_hash,
        Document.workspace_id == current_workspace.id
    ).first()
    if existing:
        if not existing.is_deleted:
            raise HTTPException(status_code=400, detail="This document has already been uploaded to your workspace.")
        else:
            # Clean up soft-deleted record to avoid duplicate record in same workspace
            db.delete(existing)
            db.flush()
        
    import uuid
    doc_id = str(uuid.uuid4())
    file_path = storage_service.save_kb_document(
        subject_id=subject_id, 
        filename=file.filename, 
        content=file_bytes,
        workspace_id=current_workspace.id,
        document_id=doc_id
    )
    safe_filename = os.path.basename(file_path)
        
    try:
        # 1. Parse text
        pages = rag_service.extract_text(file_path, safe_filename)
        # 2. Chunk text
        chunks = rag_service.chunk_text(pages)
        
        # 3. Create document record
        clean_title = rag_service._sanitize_unicode(os.path.splitext(safe_filename)[0])
        clean_filename = rag_service._sanitize_unicode(safe_filename)
        doc = Document(
            id=doc_id,
            title=clean_title or "Uploaded Document",
            filename=clean_filename,
            file_path=file_path,
            file_hash=file_hash,
            uploader_id=current_user.id,
            workspace_id=current_workspace.id,
            subject_id=subject_id
        )
        db.add(doc)
        db.flush() # persist doc id
        
        # 4. Save chunks to db & vector index
        db_chunks = []
        for c in chunks:
            chunk_obj = DocumentChunk(
                document_id=doc.id,
                content=c["content"],
                page_number=c["page_number"],
                chunk_index=c["chunk_index"]
            )
            db.add(chunk_obj)
            db_chunks.append(chunk_obj)
        db.flush()
        
        # Format index payload
        rag_chunks = [
            {
                "chunk_id": c.id,
                "content": c.content,
                "page_number": c.page_number,
                "chunk_index": c.chunk_index
            }
            for c in db_chunks
        ]
        
        # 5. Index into FAISS / Chroma
        rag_service.index_document(
            document_id=doc.id,
            doc_title=doc.title,
            subject_id=subject_id,
            workspace_id=doc.workspace_id,
            chunks=rag_chunks
        )
        
        db.commit()
        db.refresh(doc)
        return doc
    except Exception as e:
        db.rollback()
        storage_service.delete_document(file_path)
        raise HTTPException(status_code=500, detail=f"Failed to process document: {str(e)}")

@router.get("/documents", response_model=List[DocumentResponse])
def list_documents(
    subject_id: Optional[str] = None,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lists all uploaded documents in the active workspace."""
    query = db.query(Document).filter(
        Document.workspace_id == current_workspace.id,
        Document.is_deleted == False
    )
    if subject_id:
        from sqlalchemy import func
        query = query.filter(func.lower(Document.subject_id) == func.lower(subject_id.strip()))
    return query.order_by(Document.created_at.desc()).all()

@router.get("/subjects")
def get_kb_subjects(
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Returns all distinct Knowledge Base subjects with document counts in the active workspace.
    """
    docs = db.query(Document).filter(
        Document.workspace_id == current_workspace.id,
        Document.is_deleted == False
    ).all()
    subjects_map: Dict[str, Dict[str, Any]] = {}
    
    for d in docs:
        sid = d.subject_id or "general_101"
        if sid not in subjects_map:
            subjects_map[sid] = {
                "subject_id": sid,
                "name": sid.replace("_", " ").title(),
                "document_count": 0,
                "documents": []
            }
        subjects_map[sid]["document_count"] += 1
        subjects_map[sid]["documents"].append({
            "id": d.id,
            "title": d.title,
            "filename": d.filename
        })
        
    return list(subjects_map.values())

@router.post("/search", response_model=List[SearchResultItem])
def search_kb(
    query_in: SearchQuery,
    document_ids: Optional[List[str]] = Query(None),
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(get_current_user)
):
    """Semantic searches the index using cosine similarity and document filters."""
    results = rag_service.search_similarity(
        query_in.query, 
        limit=query_in.limit, 
        document_ids=document_ids,
        workspace_id=current_workspace.id
    )
    
    resp = []
    for r in results:
        resp.append(SearchResultItem(
            chunk_id=r["chunk_id"],
            content=r["content"],
            page_number=r["page_number"],
            document_title=r["doc_title"],
            score=r["score"]
        ))
    return resp

@router.post("/generate-questions", response_model=List[QuestionResponse], dependencies=[Depends(rate_limit_dependency(max_requests=10, window_seconds=60))])
def generate_ai_questions(
    config: AIQuestionGenConfig,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    RAG dynamic generation workflow.
    Retrieves matching chunks from vector store, triggers Gemini to build questions,
    and saves them as unapproved questions in the Database.
    """
    # 1. Retrieve related context chunks based on config topic or subject
    doc_ids = config.document_ids
    if not doc_ids and config.subject_id:
        from sqlalchemy import func
        docs = db.query(Document).filter(
            func.lower(Document.subject_id) == func.lower(config.subject_id.strip()),
            Document.workspace_id == current_workspace.id,
            Document.is_deleted == False
        ).all()
        doc_ids = [d.id for d in docs]
        
    query = config.topic if config.topic else f"Questions about subject"
    chunks = rag_service.search_similarity(
        query, 
        limit=10, 
        document_ids=doc_ids,
        workspace_id=current_workspace.id
    )
    
    if not chunks:
        chunks = [{
            "chunk_id": "mock_chunk_1",
            "doc_title": "Mock RAG Document",
            "content": f"Topic: {config.topic or 'General'}. This is a mock RAG context generated as a fallback."
        }]
        
    # 2. Call Gemini question generator
    try:
        raw_questions = ai_service.generate_questions(
            context_chunks=chunks,
            question_type=config.question_type,
            difficulty=config.difficulty,
            count=config.count,
            topic=config.topic
        )
        
        db_questions = []
        for q in raw_questions:
            # Check options conversion
            opts_str = json.dumps(q.get("options")) if q.get("options") else None
            
            db_q = Question(
                subject_id=config.subject_id,
                question_type=config.question_type,
                question_text=q.get("question_text"),
                options_json=opts_str,
                correct_answer=str(q.get("correct_answer")),
                explanation=q.get("explanation"),
                difficulty=config.difficulty,
                bloom_level=q.get("bloom_level", "applying"),
                estimated_time_seconds=int(q.get("estimated_time_seconds", 60)),
                topic=q.get("topic"),
                subtopic=q.get("subtopic"),
                citation_chunk_id=q.get("citation_chunk_id"),
                confidence_score=str(q.get("confidence_score", "1.0")),
                is_approved=False
            )
            db.add(db_q)
            db_questions.append(db_q)
            
        db.commit()
        for q in db_questions:
            db.refresh(q)
        return db_questions
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Question Generation failed: {str(e)}")

class PracticeAnswerCheck(BaseModel):
    selected_answer: str


def _can_manage_bank_question(
    q: Question,
    current_user: User,
    workspace_id: str,
    db: Session,
) -> bool:
    if current_user.role in ("super_admin", "inst_admin"):
        return True
    if q.is_public_practice and not q.created_by:
        return False
    if q.workspace_id == workspace_id or q.created_by == current_user.id:
        return True
    if q.exam_id:
        ex = db.query(Exam).filter(Exam.id == q.exam_id).first()
        if ex and (ex.workspace_id == workspace_id or ex.created_by == current_user.id):
            return True
    return False


@router.get("/questions", response_model=List[QuestionResponse])
def list_questions(
    db: Session = Depends(get_db),
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    subject_id: Optional[str] = None,
    difficulty: Optional[str] = None,
    is_approved: Optional[bool] = None
):
    """Lists questions authorized for the current teacher workspace (never cross-workspace leaks)."""
    my_exam_ids = [
        e.id
        for e in db.query(Exam.id).filter(
            Exam.is_deleted == False,
            or_(Exam.workspace_id == current_workspace.id, Exam.created_by == current_user.id)
        ).all()
    ]
    query = db.query(Question).filter(Question.is_deleted == False)
    if current_user.role != "super_admin":
        access_clauses = [
            Question.is_public_practice == True,
            Question.workspace_id == current_workspace.id,
            Question.created_by == current_user.id,
        ]
        if my_exam_ids:
            access_clauses.append(Question.exam_id.in_(my_exam_ids))
        query = query.filter(or_(*access_clauses))

    if subject_id:
        query = query.filter(func.lower(Question.subject_id) == func.lower(subject_id.strip()))
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    if is_approved is not None:
        query = query.filter(Question.is_approved == is_approved)
    return query.all()


@router.get("/questions/bank")
def list_bank_questions(
    subject_id: Optional[str] = None,
    category: Optional[str] = None,
    company_name: Optional[str] = None,
    question_bank_set_id: Optional[str] = None,
    difficulty: Optional[str] = None,
    question_type: Optional[str] = None,
    scope: Optional[str] = Query(None, description="all | my_bank | curated"),
    search: Optional[str] = None,
    tags: Optional[str] = None,
    skip: int = 0,
    limit: Optional[int] = Query(None, ge=1, le=3000),
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Returns authorized Question Bank items for Teachers / Admins:
    - Shared curated practice bank (is_public_practice == True, exam_id is None)
    - Teacher's own workspace bank questions (workspace_id / created_by / own exam bank)
    Strictly prevents exposing private questions from other teachers or institutions.
    """
    my_exam_ids = [
        e.id
        for e in db.query(Exam.id).filter(
            Exam.is_deleted == False,
            or_(Exam.workspace_id == current_workspace.id, Exam.created_by == current_user.id)
        ).all()
    ]

    query = db.query(Question).filter(
        Question.is_deleted == False,
        or_(Question.is_bank_question == True, Question.is_public_practice == True, Question.is_approved == True)
    )

    my_clauses = [
        Question.workspace_id == current_workspace.id,
        Question.created_by == current_user.id,
    ]
    if my_exam_ids:
        my_clauses.append(Question.exam_id.in_(my_exam_ids))

    scope_val = (scope or "all").lower().strip()
    if scope_val == "curated":
        query = query.filter(Question.is_public_practice == True)
    elif scope_val == "my_bank":
        query = query.filter(or_(*my_clauses))
    elif current_user.role != "super_admin":
        query = query.filter(or_(Question.is_public_practice == True, *my_clauses))

    if subject_id:
        query = query.filter(Question.subject_id == subject_id)
    if question_bank_set_id:
        query = query.filter(Question.question_bank_set_id == question_bank_set_id)
    if category and category.lower() != "all":
        query = query.filter(func.lower(Question.category) == category.strip().lower())
    if company_name and company_name.lower() != "all":
        query = query.filter(func.lower(Question.company_name) == company_name.strip().lower())
    if difficulty and difficulty.lower() != "all":
        query = query.filter(func.lower(Question.difficulty) == difficulty.strip().lower())
    if question_type and question_type.lower() != "all":
        query = query.filter(func.lower(Question.question_type) == question_type.strip().lower())
    if search and search.strip():
        term = f"%{search.strip().lower()}%"
        query = query.filter(
            or_(
                func.lower(Question.question_text).like(term),
                func.lower(Question.topic).like(term),
                func.lower(Question.category).like(term),
                func.lower(Question.company_name).like(term),
                func.lower(Question.tags).like(term),
            )
        )
    if tags:
        query = query.filter(Question.tags.contains(tags))

    ordered_q = query.order_by(Question.created_at.desc())
    if skip:
        ordered_q = ordered_q.offset(skip)
    if limit is not None:
        ordered_q = ordered_q.limit(limit)
    questions = ordered_q.all()
    return [
        {
            "id": q.id,
            "question_bank_set_id": q.question_bank_set_id,
            "subject_id": q.subject_id,
            "subject_name": q.subject.name if q.subject else (q.category or "General"),
            "category": q.category or (q.subject.name if q.subject else "General"),
            "company_name": q.company_name,
            "question_type": q.question_type,
            "question_text": q.question_text,
            "options_json": q.options_json,
            "correct_answer": q.correct_answer,
            "explanation": q.explanation,
            "formula": q.formula,
            "difficulty": q.difficulty,
            "bloom_level": q.bloom_level,
            "topic": q.topic,
            "subtopic": q.subtopic,
            "is_approved": q.is_approved,
            "is_bank_question": q.is_bank_question,
            "is_public_practice": bool(q.is_public_practice),
            "can_manage": _can_manage_bank_question(q, current_user, current_workspace.id, db),
            "tags": q.tags,
            "created_at": q.created_at.isoformat() if q.created_at else ""
        }
        for q in questions
    ]


@router.get("/questions/practice")
def list_public_practice_questions(
    category: Optional[str] = None,
    company_name: Optional[str] = None,
    question_bank_set_id: Optional[str] = None,
    topic: Optional[str] = None,
    difficulty: Optional[str] = None,
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Published Student & Teacher Practice Question Bank.
    Strictly isolated: exposes ONLY published curated practice questions
    (is_public_practice == True, is_approved == True, exam_id IS NULL).
    Never exposes answers inline — learners reveal solutions per question or via Answer Key.
    """
    base_filter = [
        Question.is_deleted == False,
        Question.is_public_practice == True,
        Question.is_approved == True,
        Question.exam_id.is_(None),
    ]
    categories = sorted({r[0] for r in db.query(Question.category).filter(*base_filter).distinct().all() if r[0]})
    companies = sorted({r[0] for r in db.query(Question.company_name).filter(*base_filter).distinct().all() if r[0]})
    topics = sorted({r[0] for r in db.query(Question.topic).filter(*base_filter).distinct().all() if r[0]})

    query = db.query(Question).filter(*base_filter)
    if question_bank_set_id:
        query = query.filter(Question.question_bank_set_id == question_bank_set_id)
    if category and category.lower() != "all":
        query = query.filter(func.lower(Question.category) == category.strip().lower())
    if company_name and company_name.lower() != "all":
        query = query.filter(func.lower(Question.company_name) == company_name.strip().lower())
    if topic and topic.lower() != "all":
        query = query.filter(func.lower(Question.topic) == topic.strip().lower())
    if difficulty and difficulty.lower() != "all":
        query = query.filter(func.lower(Question.difficulty) == difficulty.strip().lower())
    if search and search.strip():
        term = f"%{search.strip().lower()}%"
        query = query.filter(
            or_(
                func.lower(Question.question_text).like(term),
                func.lower(Question.topic).like(term),
                func.lower(Question.category).like(term),
                func.lower(Question.company_name).like(term),
            )
        )

    total = query.count()
    items = query.order_by(Question.category.asc(), Question.created_at.desc()).offset(skip).limit(limit).all()

    return {
        "total": total,
        "categories": categories,
        "companies": companies,
        "topics": topics,
        "items": [
            {
                "id": q.id,
                "question_bank_set_id": q.question_bank_set_id,
                "category": q.category or (q.subject.name if q.subject else "General"),
                "company_name": q.company_name,
                "topic": q.topic or "General",
                "difficulty": q.difficulty or "medium",
                "question_type": q.question_type or "MCQ",
                "question_text": q.question_text,
                "options_json": q.options_json,
                "tags": q.tags,
            }
            for q in items
        ],
    }


STATIC_QB_DIR = Path(__file__).resolve().parent.parent / "static" / "question_banks"


def _resolve_qb_disk_path(url: Optional[str]) -> Optional[Path]:
    if not url:
        return None
    fname = os.path.basename(url.strip().split("?")[0])
    if not fname or fname in (".", ".."):
        return None
    persist_dir = Path(settings.UPLOAD_DIR) / "question_banks"
    persist_dir.mkdir(parents=True, exist_ok=True)
    for d in (persist_dir, STATIC_QB_DIR):
        p = (d / fname).resolve()
        try:
            p.relative_to(d.resolve())
        except ValueError:
            continue
        if p.is_file():
            return p
    return None


def _resolve_qb_user_from_request(request: Request, token: Optional[str], db: Session) -> Optional[User]:
    auth_header = request.headers.get("Authorization") or ""
    raw = None
    if auth_header.startswith("Bearer "):
        raw = auth_header.split(" ", 1)[1].strip()
    elif token:
        raw = token.strip()
    elif request.cookies:
        raw = request.cookies.get("token") or request.cookies.get("access_token") or request.cookies.get("auth_token")
    if not raw:
        return None
    try:
        payload = jwt.decode(raw, settings.SECRET_KEY, algorithms=["HS256"], options={"verify_exp": False})
        uid = payload.get("sub")
        if not uid or payload.get("type") != "access":
            return None
        return db.query(User).filter(User.id == uid, User.is_deleted == False).first()
    except Exception:
        return None


@router.get("/question-bank-sets")
def list_question_bank_sets(
    category: Optional[str] = None,
    exam_name: Optional[str] = None,
    company_name: Optional[str] = None,
    difficulty: Optional[str] = None,
    search: Optional[str] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(24, ge=1, le=100),
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: Session = Depends(get_db),
):
    """Lists curated 50+ complete Question Bank Sets with counts, filters & PDF/DOCX metadata."""
    is_admin = bool(current_user and current_user.role in ("super_admin", "inst_admin", "admin"))
    q = db.query(QuestionBankSet).filter(QuestionBankSet.is_deleted == False)
    if not is_admin:
        q = q.filter(QuestionBankSet.is_published == True, QuestionBankSet.is_public_practice == True)

    facet_rows = q.with_entities(
        QuestionBankSet.category,
        QuestionBankSet.category_display,
        QuestionBankSet.exam_name,
        QuestionBankSet.company_name,
    ).all()
    cat_map: Dict[str, str] = {}
    exams = set()
    companies = set()
    for c, cd, ex, comp in facet_rows:
        if c:
            cat_map[c] = cd or c
        if ex:
            exams.add(ex)
        if comp:
            companies.add(comp)

    if category and category.lower() != "all":
        q = q.filter(or_(func.lower(QuestionBankSet.category) == category.strip().lower(), func.lower(QuestionBankSet.category_display) == category.strip().lower()))
    if exam_name and exam_name.lower() != "all":
        q = q.filter(func.lower(QuestionBankSet.exam_name).like(f"%{exam_name.strip().lower()}%"))
    if company_name and company_name.lower() != "all":
        q = q.filter(func.lower(QuestionBankSet.company_name).like(f"%{company_name.strip().lower()}%"))
    if difficulty and difficulty.lower() != "all":
        q = q.filter(func.lower(QuestionBankSet.difficulty) == difficulty.strip().lower())
    if search and search.strip():
        t = f"%{search.strip()}%"
        q = q.filter(or_(
            QuestionBankSet.title.ilike(t),
            QuestionBankSet.description.ilike(t),
            QuestionBankSet.category_display.ilike(t),
            QuestionBankSet.topic.ilike(t),
            QuestionBankSet.exam_name.ilike(t),
            QuestionBankSet.company_name.ilike(t),
        ))

    total = q.count()
    items = q.order_by(QuestionBankSet.display_order.asc()).offset((page - 1) * limit).limit(limit).all()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": max(1, (total + limit - 1) // limit),
        "categories": [{"slug": k, "name": v} for k, v in sorted(cat_map.items(), key=lambda kv: kv[1])],
        "exams": sorted(exams),
        "companies": sorted(companies),
        "items": [
            {
                "id": s.id,
                "slug": s.slug,
                "title": s.title,
                "description": s.description,
                "category": s.category,
                "category_display": s.category_display,
                "subcategory": s.subcategory,
                "exam_name": s.exam_name,
                "company_name": s.company_name,
                "subject": s.subject,
                "topic": s.topic,
                "difficulty": s.difficulty,
                "total_questions": s.total_questions,
                "pages_count": s.pages_count,
                "pdf_url": f"/api/v1/kb/question-bank-sets/{s.id}/file?format=pdf",
                "docx_url": f"/api/v1/kb/question-bank-sets/{s.id}/file?format=docx",
                "pdf_size_mb": s.pdf_size_mb,
                "docx_size_mb": s.docx_size_mb,
                "is_published": s.is_published,
            }
            for s in items
        ],
    }


@router.get("/question-bank-sets/{set_id}")
def get_question_bank_set_detail(
    set_id: str,
    include_solutions: bool = Query(False),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Returns one Question Bank Set and all its questions cleanly.
    By default omits answer keys/solutions (`include_solutions=False`) so students practice without inline hints!
    Pass `include_solutions=true` ONLY for explicit Solution/Answer-Key modal or Teacher paper import.
    """
    qb_set = db.query(QuestionBankSet).filter(
        or_(QuestionBankSet.id == set_id, QuestionBankSet.slug == set_id),
        QuestionBankSet.is_deleted == False,
    ).first()
    if not qb_set:
        raise HTTPException(status_code=404, detail="Question bank set not found.")
    is_admin = current_user.role in ("super_admin", "inst_admin", "admin")
    if (not qb_set.is_published or not qb_set.is_public_practice) and not is_admin:
        raise HTTPException(status_code=403, detail="This Question Bank set is not published.")

    qs = (
        db.query(Question)
        .filter(
            Question.question_bank_set_id == qb_set.id,
            Question.is_deleted == False,
            Question.is_public_practice == True,
            Question.exam_id.is_(None),
        )
        .order_by(Question.created_at.asc(), Question.id.asc())
        .all()
    )
    refs = []
    if qb_set.references_json:
        try:
            refs = json.loads(qb_set.references_json)
        except Exception:
            refs = []

    serialized_qs = []
    for idx_q, q in enumerate(qs, start=1):
        entry: Dict[str, Any] = {
            "id": q.id,
            "number": idx_q,
            "question_type": q.question_type or "MCQ",
            "question_text": q.question_text,
            "options_json": q.options_json,
            "topic": q.topic or qb_set.topic,
            "difficulty": q.difficulty or "medium",
        }
        if include_solutions:
            entry["correct_answer"] = q.correct_answer
            entry["explanation"] = q.explanation
            entry["formula"] = q.formula
            entry["reference"] = q.reference_text
        serialized_qs.append(entry)

    return {
        "set": {
            "id": qb_set.id,
            "slug": qb_set.slug,
            "title": qb_set.title,
            "description": qb_set.description,
            "category": qb_set.category,
            "category_display": qb_set.category_display,
            "subcategory": qb_set.subcategory,
            "exam_name": qb_set.exam_name,
            "company_name": qb_set.company_name,
            "subject": qb_set.subject,
            "topic": qb_set.topic,
            "difficulty": qb_set.difficulty,
            "total_questions": len(serialized_qs),
            "pages_count": qb_set.pages_count,
            "pdf_url": f"/api/v1/kb/question-bank-sets/{qb_set.id}/file?format=pdf",
            "docx_url": f"/api/v1/kb/question-bank-sets/{qb_set.id}/file?format=docx",
            "pdf_size_mb": qb_set.pdf_size_mb,
            "docx_size_mb": qb_set.docx_size_mb,
            "references": refs,
        },
        "questions": serialized_qs,
    }


@router.get("/question-bank-sets/{set_id}/solutions")
def get_question_bank_set_solutions(
    set_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Returns separate Answer Key table & Detailed Solutions exclusively for published public practice sets."""
    detail = get_question_bank_set_detail(set_id=set_id, include_solutions=True, current_user=current_user, db=db)
    qs = detail["questions"]
    return {
        "set_id": detail["set"]["id"],
        "title": detail["set"]["title"],
        "answer_key": [
            {
                "question_id": q["id"],
                "number": q["number"],
                "correct_answer": q["correct_answer"],
                "topic": q["topic"],
                "difficulty": q["difficulty"],
            }
            for q in qs
        ],
        "solutions": [
            {
                "question_id": q["id"],
                "number": q["number"],
                "correct_answer": q["correct_answer"],
                "explanation": q["explanation"],
                "formula": q.get("formula"),
                "reference": q.get("reference"),
            }
            for q in qs
        ],
    }


@router.get("/question-bank-sets/{set_id}/file")
def download_question_bank_set_file(
    set_id: str,
    request: Request,
    format: str = Query("pdf"),
    download: bool = Query(False),
    token: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """Streams or downloads a complete Question Bank Set PDF or Word DOCX document cleanly."""
    qb_set = db.query(QuestionBankSet).filter(
        or_(QuestionBankSet.id == set_id, QuestionBankSet.slug == set_id),
        QuestionBankSet.is_deleted == False,
    ).first()
    if not qb_set:
        raise HTTPException(status_code=404, detail="Question bank set not found.")
    user = _resolve_qb_user_from_request(request, token, db)
    if not user:
        raise HTTPException(status_code=401, detail="Authentication required.")
    is_admin = user.role in ("super_admin", "inst_admin", "admin")
    if (not qb_set.is_published or not qb_set.is_public_practice) and not is_admin:
        raise HTTPException(status_code=403, detail="Question bank set is unpublished.")

    want_docx = format.strip().lower() in ("docx", "word", "doc")
    chosen_url = qb_set.docx_url if want_docx else qb_set.pdf_url
    disk_path = _resolve_qb_disk_path(chosen_url)
    if not disk_path:
        raise HTTPException(status_code=404, detail="Question bank document not found on storage.")

    media_type, _ = mimetypes.guess_type(str(disk_path))
    if want_docx or disk_path.suffix.lower() == ".docx":
        media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        disposition = "attachment"
    else:
        disposition = "attachment" if download else "inline"
    safe_name = "".join(c for c in qb_set.title if c.isalnum() or c in (" ", "-", "_")).strip() or qb_set.slug
    return FileResponse(
        path=str(disk_path),
        media_type=media_type or "application/pdf",
        headers={"Content-Disposition": f'{disposition}; filename="{safe_name}{disk_path.suffix}"'},
    )


@router.post("/question-bank-sets/{set_id}/publish")
def toggle_question_bank_set_publish(
    set_id: str,
    is_published: bool = Query(...),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db),
):
    if current_user.role not in ("super_admin", "inst_admin", "admin"):
        raise HTTPException(status_code=403, detail="Only administrators can publish or archive system Question Bank sets.")
    qb_set = db.query(QuestionBankSet).filter(QuestionBankSet.id == set_id, QuestionBankSet.is_deleted == False).first()
    if not qb_set:
        raise HTTPException(status_code=404, detail="Question bank set not found.")
    qb_set.is_published = bool(is_published)
    db.commit()
    return {"success": True, "id": qb_set.id, "is_published": qb_set.is_published}


@router.post("/questions/practice/{question_id}/check")
def check_public_practice_answer(
    question_id: str,
    payload: PracticeAnswerCheck,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Verifies a student's selected answer against a published practice question and
    returns the verified correct answer and step-by-step explanation.
    """
    q = db.query(Question).filter(
        Question.id == question_id,
        Question.is_deleted == False,
        Question.is_public_practice == True,
        Question.is_approved == True,
        Question.exam_id.is_(None),
    ).first()
    if not q:
        raise HTTPException(status_code=404, detail="Published practice question not found.")

    selected = (payload.selected_answer or "").strip()
    correct = (q.correct_answer or "").strip()
    is_correct = selected.lower() == correct.lower()

    if not is_correct and q.options_json:
        try:
            opts = json.loads(q.options_json)
            if isinstance(opts, list) and len(correct) == 1 and correct.upper() in ("A", "B", "C", "D", "E"):
                idx = ord(correct.upper()) - 65
                if 0 <= idx < len(opts):
                    is_correct = selected.lower() == str(opts[idx]).strip().lower()
        except Exception:
            pass

    return {
        "question_id": q.id,
        "is_correct": is_correct,
        "correct_answer": q.correct_answer,
        "explanation": q.explanation or "Verified answer key from Testora Quiz practice bank.",
    }


@router.post("/questions/bank")
def create_bank_question(
    question_in: QuestionCreate,
    tags: Optional[str] = None,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    from app.models.institution import get_or_create_subject
    subj_name = question_in.subject_id or question_in.category or "General"
    subj_obj = get_or_create_subject(db, subj_name)

    q = Question(
        subject_id=subj_obj.id,
        question_type=question_in.question_type,
        question_text=question_in.question_text,
        options_json=question_in.options_json,
        correct_answer=question_in.correct_answer,
        explanation=question_in.explanation,
        difficulty=question_in.difficulty,
        bloom_level=question_in.bloom_level or "applying",
        topic=question_in.topic or "General",
        subtopic=question_in.subtopic,
        category=question_in.category or subj_name,
        company_name=question_in.company_name,
        is_approved=True,
        is_bank_question=True,
        is_public_practice=False,
        workspace_id=current_workspace.id,
        created_by=current_user.id,
        tags=tags or question_in.tags or "custom,bank"
    )
    db.add(q)
    db.commit()
    db.refresh(q)
    return {"message": "Question added to bank successfully", "id": q.id}


@router.post("/questions/{question_id}/save-to-bank")
def save_question_to_bank(
    question_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Marks an authorized exam question as a persistent workspace bank question."""
    q = db.query(Question).filter(Question.id == question_id, Question.is_deleted == False).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    if not _can_manage_bank_question(q, current_user, current_workspace.id, db):
        raise HTTPException(status_code=403, detail="Not authorized to modify this question.")
    q.is_bank_question = True
    q.is_approved = True
    if not q.workspace_id:
        q.workspace_id = current_workspace.id
    if not q.created_by:
        q.created_by = current_user.id
    db.commit()
    return {"message": "Question saved to Question Bank", "id": q.id}


@router.put("/questions/{question_id}", response_model=QuestionResponse)
def update_question(
    question_id: str,
    question_in: QuestionCreate,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Updates authorized question fields manually."""
    q = db.query(Question).filter(Question.id == question_id, Question.is_deleted == False).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    if not _can_manage_bank_question(q, current_user, current_workspace.id, db):
        raise HTTPException(status_code=403, detail="You can only edit questions owned by your workspace.")

    q.question_text = question_in.question_text
    q.options_json = question_in.options_json
    q.correct_answer = question_in.correct_answer
    q.explanation = question_in.explanation
    q.difficulty = question_in.difficulty
    q.bloom_level = question_in.bloom_level or q.bloom_level
    q.estimated_time_seconds = question_in.estimated_time_seconds or q.estimated_time_seconds
    q.topic = question_in.topic
    q.subtopic = question_in.subtopic
    if question_in.category is not None:
        q.category = question_in.category
    if question_in.company_name is not None:
        q.company_name = question_in.company_name

    db.add(q)
    db.commit()
    db.refresh(q)
    return q


@router.post("/questions/{question_id}/approve")
def approve_question(
    question_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Approves an authorized question for test builders."""
    q = db.query(Question).filter(Question.id == question_id, Question.is_deleted == False).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    if not _can_manage_bank_question(q, current_user, current_workspace.id, db):
        raise HTTPException(status_code=403, detail="Not authorized to approve this question.")
    q.is_approved = True
    db.add(q)
    db.commit()
    return {"message": "Question approved."}


@router.delete("/questions/{question_id}")
def delete_question(
    question_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Soft deletes an authorized question."""
    q = db.query(Question).filter(Question.id == question_id, Question.is_deleted == False).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    if not _can_manage_bank_question(q, current_user, current_workspace.id, db):
        raise HTTPException(status_code=403, detail="You can only delete questions owned by your workspace.")
    q.delete()
    db.commit()
    return {"message": "Question deleted."}

@router.delete("/documents/{doc_id}")
def delete_document(
    doc_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """Soft deletes a document and removes it from RAG index."""
    doc = db.query(Document).filter(
        Document.id == doc_id,
        Document.workspace_id == current_workspace.id,
        Document.is_deleted == False
    ).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
        
    doc.delete()
    
    try:
        rag_service.remove_document_from_index(doc_id)
    except Exception:
        pass
        
    if doc.file_path:
        storage_service.delete_document(doc.file_path)
            
    db.commit()
    return {"message": "Document deleted successfully."}

@router.post("/questions/batch-approve")
def batch_approve_questions(
    req: BatchApproveRequest,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    query = db.query(Question).filter(Question.is_approved == False, Question.is_deleted == False)
    if req.question_ids:
        query = query.filter(Question.id.in_(req.question_ids))
    elif req.subject_id:
        from sqlalchemy import func
        query = query.filter(func.lower(Question.subject_id) == func.lower(req.subject_id.strip()))
        
    count = query.update({Question.is_approved: True}, synchronize_session=False)
    db.commit()
    return {"message": f"Approved {count} questions successfully.", "count": count}

@router.post("/questions/{question_id}/refine", response_model=QuestionResponse)
def refine_question_with_ai(
    question_id: str,
    req: RefineQuestionRequest,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    q = db.query(Question).filter(Question.id == question_id, Question.is_deleted == False).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
        
    custom_inst = req.instruction if req.instruction and req.instruction.strip() else "Improve phrasing, enhance distractor options to be more plausible, and make explanation clearer."
    
    prompt = f"""
    Refine and polish the following quiz question based on this teacher instruction: "{custom_inst}"
    
    Current Question:
    Question: {q.question_text}
    Type: {q.question_type}
    Current Options: {q.options_json}
    Current Answer: {q.correct_answer}
    Current Explanation: {q.explanation}
    
    Return a JSON object matching this exact structure:
    {{
      "question_text": "Refined clear question prompt",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Correct answer matching options exactly",
      "explanation": "Clear refined explanation"
    }}
    """
    
    try:
        raw_res = ai_service._call_gemini(prompt, json_mode=True)
        data = json.loads(raw_res)
        
        q.question_text = data.get("question_text", q.question_text)
        if data.get("options") and isinstance(data.get("options"), list):
            q.options_json = json.dumps(data.get("options"))
        if data.get("correct_answer"):
            q.correct_answer = data.get("correct_answer")
        if data.get("explanation"):
            q.explanation = data.get("explanation")
            
        db.commit()
        db.refresh(q)
        return q
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to refine question: {str(e)}")

@router.get("/documents/{document_id}/download")
def download_document(
    document_id: str,
    current_workspace: Workspace = Depends(get_current_workspace),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Serves the raw uploaded document file from backend/uploads/kb_documents/ for authorized workspace members."""
    doc = db.query(Document).filter(
        Document.id == document_id,
        Document.workspace_id == current_workspace.id,
        Document.is_deleted == False
    ).first()
    if not doc or not doc.file_path:
        raise HTTPException(status_code=404, detail="Document file not found on server storage")
        
    verified_path = storage_service.get_verified_path(doc.file_path)
    return FileResponse(
        path=verified_path,
        filename=doc.filename,
        media_type="application/octet-stream"
    )
