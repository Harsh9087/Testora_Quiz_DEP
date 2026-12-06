from fastapi import FastAPI, Request, Depends
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import os
from sqlalchemy.orm import Session
from app.config import settings
from app.database import engine, Base, get_db
from app.api import auth, students, kb, exams, attempts, reports, notifications, institutions, academic, assessment_groups, workspaces, student_directories, payments, registration_forms, custom_forms, admin, preferences, support, institutional_requests, pricing_plans, feedback, mock_tests, certificates, study_materials, showcase, classrooms
from app.services.stats_service import compute_live_platform_stats

import app.models

# Seed default initial data for local development
from app.database import SessionLocal
from app.models.user import User, Student
from app.models.institution import Institution, Department, Course, Subject
from app.models.workspace import Workspace, WorkspaceMember
from app.models.student_directory import StudentDirectory, DirectoryStudent
from app.models.exam import Exam, ExamSubmission
from app.models.document import Document
from datetime import timedelta
from app.utils.timezone import now_utc
from app.utils.security import get_password_hash
from app.services.workspace_service import bootstrap_personal_workspace

def seed_initial_data():
    db = SessionLocal()
    try:
        # Seed Institution
        inst = db.query(Institution).first()
        if not inst:
            inst = Institution(name="Testora Quiz Academy")
            db.add(inst)
            db.commit()
            db.refresh(inst)

        # Seed Department
        dept = db.query(Department).first()
        if not dept:
            dept = Department(name="Computer Science & Engineering", institution_id=inst.id)
            db.add(dept)
            db.commit()
            db.refresh(dept)

        # Seed Course
        course = db.query(Course).first()
        if not course:
            course = Course(name="B.Tech Computer Science", department_id=dept.id)
            db.add(course)
            db.commit()
            db.refresh(course)

        # Seed Subject
        subj = db.query(Subject).first()
        if not subj:
            subj = Subject(name="Database Systems & Data Structures", course_id=course.id)
            db.add(subj)
            db.commit()
            db.refresh(subj)

        # Seed Super Admin User (configurable via environment variables)
        admin_email = os.getenv("SUPER_ADMIN_EMAIL", "admin@aegeus.edu").strip()
        admin_password = os.getenv("SUPER_ADMIN_PASSWORD", "securepassword")
        admin_user = db.query(User).filter(User.email == admin_email).first()
        if not admin_user:
            admin_user = User(
                email=admin_email,
                hashed_password=get_password_hash(admin_password),
                full_name=os.getenv("SUPER_ADMIN_NAME", "Platform Super Administrator"),
                role="super_admin",
                institution_id=inst.id,
                is_active=True,
                credits_balance=999999,
                bonus_credits=0
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
            bootstrap_personal_workspace(admin_user, db)
            if admin_password == "securepassword":
                print("[SECURITY WARNING] Super-admin initialized with default password. Update 'SUPER_ADMIN_PASSWORD' in .env for production!")

        # Seed Teacher User
        teacher = db.query(User).filter(User.email == "teacher@aegeus.edu").first()
        if not teacher:
            teacher = User(
                email="teacher@aegeus.edu",
                hashed_password=get_password_hash("securepassword"),
                full_name="Dr. Sarah Jenkins",
                role="teacher",
                institution_id=inst.id,
                is_active=True,
                credits_balance=0,
                bonus_credits=500,
                bonus_credits_expires_at=now_utc() + timedelta(days=15)
            )
            db.add(teacher)
            db.commit()
            db.refresh(teacher)
        else:
            if getattr(teacher, "bonus_credits_expires_at", None) is None:
                teacher.bonus_credits = 500
                teacher.bonus_credits_expires_at = now_utc() + timedelta(days=15)
                db.commit()
        # Bootstrap Personal Workspace for Teacher
        teacher_ws = bootstrap_personal_workspace(teacher, db)

        # Backfill existing exams & documents to teacher workspace if unassigned
        db.query(Exam).filter(Exam.workspace_id == None).update(
            {"workspace_id": teacher_ws.id, "created_by": teacher.id},
            synchronize_session=False
        )
        db.query(Document).filter(Document.workspace_id == None).update(
            {"workspace_id": teacher_ws.id},
            synchronize_session=False
        )
        db.commit()

        # Seed Default Student Directory for Teacher
        sample_dir = db.query(StudentDirectory).filter(
            StudentDirectory.workspace_id == teacher_ws.id,
            StudentDirectory.is_deleted == False
        ).first()
        if not sample_dir:
            sample_dir = StudentDirectory(
                workspace_id=teacher_ws.id,
                name="CE 3rd Year - Morning Batch",
                description="Computer Engineering Class of 2026",
                created_by=teacher.id,
                is_active=True
            )
            db.add(sample_dir)
            db.flush()

            # Add sample directory students
            sample_students = [
                ("Alex Johnson", "student@aegeus.edu", "CS-2026-001", "+1-555-0101"),
                ("Priya Patel", "priya.patel@aegeus.edu", "CS-2026-002", "+1-555-0102"),
                ("Rahul Sharma", "rahul.sharma@aegeus.edu", "CS-2026-003", "+1-555-0103"),
                ("David Chen", "david.chen@aegeus.edu", "CS-2026-004", "+1-555-0104"),
                ("Emma Watson", "emma.watson@aegeus.edu", "CS-2026-005", "+1-555-0105"),
            ]
            for name, email, roll, phone in sample_students:
                s_obj = DirectoryStudent(
                    directory_id=sample_dir.id,
                    name=name,
                    email=email,
                    roll_number=roll,
                    phone=phone,
                    status="active"
                )
                db.add(s_obj)
            db.commit()

        # Seed Academic Session & Cohort (Legacy Compatibility)
        from app.models.academic import AcademicSession, Cohort, StudentCohortMembership
        session = db.query(AcademicSession).first()
        if not session:
            session = AcademicSession(name="2026-27", institution_id=inst.id, is_active=True)
            db.add(session)
            db.commit()
            db.refresh(session)

        cohort = db.query(Cohort).first()
        if not cohort:
            cohort = Cohort(
                name="CE-3-A",
                course_id=course.id,
                academic_session_id=session.id,
                year_number=3,
                semester_number=6,
                division="A",
                is_active=True
            )
            db.add(cohort)
            db.commit()
            db.refresh(cohort)

        # Seed Student User & Profile
        student_user = db.query(User).filter(User.email == "student@aegeus.edu").first()
        if not student_user:
            student_user = User(
                email="student@aegeus.edu",
                hashed_password=get_password_hash("securepassword"),
                full_name="Alex Johnson",
                role="student",
                institution_id=inst.id,
                is_active=True
            )
            db.add(student_user)
            db.commit()
            db.refresh(student_user)

            student_profile = Student(
                user_id=student_user.id,
                institution_id=inst.id,
                roll_number="CS-2026-001",
                department_id=dept.id,
                division="A",
                batch="2026-2027",
                status="active"
            )
            db.add(student_profile)
            db.commit()
            db.refresh(student_profile)

            membership = StudentCohortMembership(
                student_id=student_profile.id,
                cohort_id=cohort.id,
                is_current=True
            )

        # Seed Mock Test Categories & Initial Mock Tests
        from app.services.mock_test_seed import seed_initial_mock_tests, seed_mock_test_categories
        seed_mock_test_categories(db)
        seed_initial_mock_tests(db)
    except Exception as e:
        print(f"Initial seed notice: {e}")
    finally:
        db.close()

from contextlib import asynccontextmanager
from sqlalchemy import text

def run_db_migrations():
    """Runs Alembic versioned migrations to ensure reproducible, version-controlled schema."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ini_path = os.path.join(base_dir, "alembic.ini")
    if os.path.exists(ini_path):
        try:
            from alembic.config import Config
            from alembic import command
            alembic_cfg = Config(ini_path)
            alembic_cfg.set_main_option("script_location", os.path.join(base_dir, "alembic"))
            command.upgrade(alembic_cfg, "head")
            print("[Migrations] Alembic schema verified at head revision.")
        except Exception as e:
            print(f"[Migrations] Alembic upgrade notice: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Automatically build database schema and seed initial demo data on startup."""
    try:
        run_db_migrations()
    except Exception as e:
        print(f"[Lifespan] Migration notice: {e}")
        print(f"Migration notice: {e}")

    try:
        Base.metadata.create_all(bind=engine)
        # Automatic column synchronization for PostgreSQL and SQLite
        with engine.connect() as conn:
            if engine.dialect.name == "postgresql":
                try:
                    conn.execute(text("ALTER TABLE mock_tests ADD COLUMN IF NOT EXISTS target_section VARCHAR(50) DEFAULT 'mock_test_library'"))
                    conn.execute(text("ALTER TABLE user_preferences ADD COLUMN IF NOT EXISTS onboarding_state TEXT"))
                    conn.commit()
                    for table_name, table in Base.metadata.tables.items():
                        res = conn.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name = :t"), {"t": table_name})
                        db_cols = {row[0] for row in res.fetchall()}
                        if not db_cols:
                            continue
                        for col in table.columns:
                            if col.name not in db_cols:
                                col_type = col.type.compile(engine.dialect)
                                conn.execute(text(f"ALTER TABLE {table_name} ADD COLUMN IF NOT EXISTS {col.name} {col_type}"))
                                conn.commit()
                except Exception:
                    pass
            for table_name, table in Base.metadata.tables.items():
                try:
                    res = conn.execute(text(f"PRAGMA table_info({table_name})"))
                    db_cols = {row[1] for row in res.fetchall()}
                    if not db_cols:
                        continue
                    for col in table.columns:
                        if col.name not in db_cols:
                            col_type = col.type.compile(engine.dialect)
                            default_clause = ""
                            if col.default is not None and hasattr(col.default, "arg"):
                                if isinstance(col.default.arg, bool):
                                    default_clause = f" DEFAULT {1 if col.default.arg else 0}"
                                elif isinstance(col.default.arg, (int, float)):
                                    default_clause = f" DEFAULT {col.default.arg}"
                                elif isinstance(col.default.arg, str):
                                    default_clause = f" DEFAULT '{col.default.arg}'"
                            conn.execute(text(f"ALTER TABLE {table_name} ADD COLUMN {col.name} {col_type}{default_clause}"))
                            conn.commit()
                            print(f"[Schema Sync] Added column '{col.name}' to table '{table_name}'")
                except Exception:
                    pass
    except Exception as e:
        print(f"Schema sync notice: {e}")

    try:
        from app.services.mock_test_seed import seed_initial_mock_tests, seed_mock_test_categories
        from app.services.study_material_seed import seed_initial_study_materials
        from app.services.question_bank_seed import seed_curated_question_bank
        from app.services.question_bank_set_seed import seed_question_bank_sets
        from app.api.classrooms import seed_open_discussion_groups
        _seed_db = SessionLocal()
        try:
            seed_mock_test_categories(_seed_db)
            seed_initial_mock_tests(_seed_db)
            seed_initial_study_materials(_seed_db)
            seed_curated_question_bank(_seed_db)
            seed_question_bank_sets(_seed_db)
            seed_open_discussion_groups(_seed_db)
        finally:
            _seed_db.close()
    except Exception as e:
        print(f"[Lifespan] Seed notice: {e}")

    if settings.ENVIRONMENT != "production":
        try:
            seed_initial_data()
        except Exception as e:
            print(f"Seed notice: {e}")
    yield

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Enterprise-grade AI-powered Examination & Student Management System",
    version="1.0.0",
    redirect_slashes=False,
    lifespan=lifespan
)

# Set up CORS middleware with safe credential handling
default_local_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3001",
    "http://localhost:3002",
    "http://127.0.0.1:3002",
    "https://testoraquiz.com",
    "https://www.testoraquiz.com",
    "https://testora-quiz-f.onrender.com",
]

raw_origins = [o.strip() for o in settings.ALLOWED_ORIGINS.split(",") if o.strip()]
frontend_origin = settings.FRONTEND_URL.rstrip("/")
if frontend_origin and frontend_origin not in raw_origins:
    raw_origins.append(frontend_origin)

for loc in default_local_origins:
    if loc not in raw_origins:
        raw_origins.append(loc)

# Ensure credentials work by stripping bare wildcard when specific origins are present
if "*" in raw_origins:
    raw_origins.remove("*")

app.add_middleware(
    CORSMiddleware,
    allow_origins=raw_origins,
    allow_origin_regex=r"^https?://([a-zA-Z0-9-]+\.)*testoraquiz\.com(:[0-9]+)?$|^https?://(localhost|127\.0\.0\.1)(:[0-9]+)?$",
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["*"],
    expose_headers=["*"]
)

@app.middleware("http")
async def add_correlation_id_middleware(request: Request, call_next):
    import uuid
    request_id = request.headers.get("x-request-id") or f"req-{uuid.uuid4().hex[:12]}"
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    import logging
    import uuid
    request_id = getattr(request.state, "request_id", None) or request.headers.get("x-request-id") or f"req-{uuid.uuid4().hex[:12]}"
    logging.getLogger("uvicorn.error").error(f"[{request_id}] Unhandled Exception on {request.url.path}: {exc}", exc_info=True)
    origin = request.headers.get("origin", "*")
    return JSONResponse(
        status_code=500,
        content={
            "detail": "An unexpected server error occurred. Please try again later.",
            "request_id": request_id
        },
        headers={
            "X-Request-ID": request_id,
            "Access-Control-Allow-Origin": origin if origin else "*",
            "Access-Control-Allow-Credentials": "true",
            "Access-Control-Allow-Headers": "*",
            "Access-Control-Allow-Methods": "*",
        }
    )

# Register routers
app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(workspaces.router, prefix=settings.API_V1_STR)
app.include_router(student_directories.router, prefix=settings.API_V1_STR)
app.include_router(students.router, prefix=settings.API_V1_STR)
app.include_router(kb.router, prefix=settings.API_V1_STR)
app.include_router(exams.router, prefix=settings.API_V1_STR)
app.include_router(attempts.router, prefix=settings.API_V1_STR)
app.include_router(reports.router, prefix=settings.API_V1_STR)
app.include_router(notifications.router, prefix=settings.API_V1_STR)
app.include_router(institutions.router, prefix=settings.API_V1_STR)
app.include_router(academic.router, prefix=settings.API_V1_STR)
app.include_router(assessment_groups.router, prefix=settings.API_V1_STR)
app.include_router(payments.router, prefix=settings.API_V1_STR)
app.include_router(registration_forms.router, prefix=settings.API_V1_STR)
app.include_router(custom_forms.router, prefix=settings.API_V1_STR)
app.include_router(admin.router, prefix=settings.API_V1_STR)
app.include_router(preferences.router, prefix=settings.API_V1_STR)
app.include_router(support.router, prefix=settings.API_V1_STR)
app.include_router(institutional_requests.router, prefix=settings.API_V1_STR)
app.include_router(institutional_requests.router, prefix="/api")
app.include_router(pricing_plans.router, prefix=settings.API_V1_STR)
app.include_router(pricing_plans.router, prefix="/api")
app.include_router(feedback.router, prefix=settings.API_V1_STR)
app.include_router(feedback.router, prefix="/api")
app.include_router(mock_tests.router, prefix=settings.API_V1_STR)
app.include_router(mock_tests.router, prefix="/api")
app.include_router(certificates.router, prefix=settings.API_V1_STR)
app.include_router(certificates.router, prefix="/api")
app.include_router(study_materials.router, prefix=settings.API_V1_STR)
app.include_router(study_materials.router, prefix="/api")
app.include_router(showcase.router, prefix=settings.API_V1_STR)
app.include_router(classrooms.router, prefix=settings.API_V1_STR)

# Static files for avatars and uploads
from fastapi.staticfiles import StaticFiles
static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
os.makedirs(os.path.join(static_dir, "avatars"), exist_ok=True)
os.makedirs(os.path.join(static_dir, "feedback_screenshots"), exist_ok=True)
os.makedirs(os.path.join(static_dir, "study_materials"), exist_ok=True)
os.makedirs(os.path.join(static_dir, "question_banks"), exist_ok=True)
os.makedirs(os.path.join(static_dir, "showcase_logos"), exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
def read_root():
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "docs_url": "/docs",
        "api_v1_base": settings.API_V1_STR
    }

@app.get("/health")
def health_check():
    ai_status = bool(settings.GEMINI_API_KEY)
    db_status = "ok"
    redis_status = "disabled"
    try:
        from app.database import engine
        from sqlalchemy import text
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        if settings.ENVIRONMENT == "production" and "sqlite" in str(engine.url):
            db_status = "unhealthy_sqlite_in_production"
    except Exception as e:
        import logging
        logging.getLogger("uvicorn.error").error(f"Health check DB error: {e}")
        db_status = "unreachable"

    if settings.REDIS_URL:
        try:
            import redis
            r = redis.from_url(settings.REDIS_URL, socket_timeout=2)
            r.ping()
            redis_status = "ok"
        except Exception as e:
            redis_status = f"unreachable: {e}"

    is_healthy = (
        db_status == "ok" and 
        (not redis_status.startswith("unreachable") if settings.REDIS_URL else True)
    )

    return {
        "status": "healthy" if is_healthy else "unhealthy",
        "database": db_status,
        "redis": redis_status,
        "ai_engine": "enabled" if ai_status else "disabled"
    }

@app.get(f"{settings.API_V1_STR}/public/platform-stats")
def get_public_platform_stats(db: Session = Depends(get_db)):
    """Genuine platform statistics retrieved directly from active database records."""
    return compute_live_platform_stats(db)

