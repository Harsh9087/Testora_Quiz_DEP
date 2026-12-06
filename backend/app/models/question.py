from sqlalchemy import Column, String, ForeignKey, Integer, Text, Boolean, Float
from sqlalchemy.orm import relationship
from app.models.base import TimeStampedModel


class QuestionBankSet(TimeStampedModel):
    __tablename__ = "question_bank_sets"

    slug = Column(String(150), unique=True, index=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=False, index=True)
    category_display = Column(String(150), nullable=False)
    subcategory = Column(String(120), nullable=True)
    exam_name = Column(String(150), nullable=True, index=True)
    company_name = Column(String(120), nullable=True, index=True)
    subject = Column(String(120), nullable=True)
    topic = Column(String(150), nullable=True)
    difficulty = Column(String(40), default="Mixed", nullable=False)

    total_questions = Column(Integer, default=50, nullable=False)
    pdf_url = Column(Text, nullable=True)
    docx_url = Column(Text, nullable=True)
    pdf_size_mb = Column(Float, default=0.0, nullable=True)
    docx_size_mb = Column(Float, default=0.0, nullable=True)
    pages_count = Column(Integer, default=10, nullable=True)
    checksum_sha256 = Column(String(64), nullable=True)
    version = Column(String(30), default="1.0", nullable=False)
    last_reviewed = Column(String(30), nullable=True)
    references_json = Column(Text, nullable=True)

    is_published = Column(Boolean, default=True, nullable=False, index=True)
    is_public_practice = Column(Boolean, default=True, nullable=False, index=True)
    validation_status = Column(String(40), default="validated", nullable=False)
    display_order = Column(Integer, default=0, nullable=False)

    questions = relationship("Question", back_populates="bank_set")


class Question(TimeStampedModel):
    __tablename__ = "questions"

    subject_id = Column(String(36), ForeignKey("subjects.id"), nullable=True)
    question_bank_set_id = Column(String(36), ForeignKey("question_bank_sets.id"), nullable=True, index=True)
    question_type = Column(String(50), nullable=False)  # MCQ, True_False, Multiple_Correct, Numerical, Fill_Blank, etc.
    question_text = Column(Text, nullable=False)
    options_json = Column(Text, nullable=True)  # JSON string representation of list of options
    correct_answer = Column(Text, nullable=False)
    explanation = Column(Text, nullable=True)
    formula = Column(Text, nullable=True)
    reference_text = Column(String(255), nullable=True)
    difficulty = Column(String(50), default="medium")
    bloom_level = Column(String(100), default="applying")
    estimated_time_seconds = Column(Integer, default=60)
    topic = Column(String(255), nullable=True)
    subtopic = Column(String(255), nullable=True)

    # RAG citations
    citation_chunk_id = Column(String(36), ForeignKey("document_chunks.id"), nullable=True)
    confidence_score = Column(String(50), default="1.0")

    is_approved = Column(Boolean, default=False)
    is_bank_question = Column(Boolean, default=False)
    is_public_practice = Column(Boolean, default=False, nullable=False)
    workspace_id = Column(String(36), ForeignKey("workspaces.id"), nullable=True, index=True)
    created_by = Column(String(36), ForeignKey("users.id"), nullable=True, index=True)
    category = Column(String(100), nullable=True, index=True)
    exam_name = Column(String(150), nullable=True, index=True)
    company_name = Column(String(100), nullable=True, index=True)
    tags = Column(Text, nullable=True)
    exam_id = Column(String(36), ForeignKey("exams.id"), nullable=True)
    version = Column(Integer, default=1)
    statistics = Column(Text, nullable=True)

    subject = relationship("Subject", back_populates="questions")
    citation_chunk = relationship("DocumentChunk")
    bank_set = relationship("QuestionBankSet", back_populates="questions")
