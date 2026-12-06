from sqlalchemy import Column, String, Integer, Text, Boolean, ForeignKey, Float, UniqueConstraint
from sqlalchemy.orm import relationship
from app.models.base import TimeStampedModel


class StudyMaterial(TimeStampedModel):
    __tablename__ = "study_materials"

    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), default="company_notes", nullable=False, index=True)
    category_display = Column(String(150), default="Company Notes (TCS, Wipro & More)", nullable=False)
    subcategory = Column(String(120), nullable=True)
    exam_name = Column(String(150), nullable=True, index=True)
    company_name = Column(String(120), nullable=True, index=True)
    subject = Column(String(120), nullable=True)
    topic = Column(String(150), nullable=True)
    difficulty = Column(String(40), default="Intermediate", nullable=False)

    # Document storage / URL (PDF + Editable Word DOCX)
    file_url = Column(Text, nullable=False)
    docx_url = Column(Text, nullable=True)
    file_type = Column(String(20), default="pdf", nullable=False)
    file_size_mb = Column(Float, default=1.5, nullable=True)
    docx_size_mb = Column(Float, default=0.0, nullable=True)
    pages_count = Column(Integer, default=10, nullable=True)

    # Manifest / Quality metadata
    version = Column(String(30), default="1.0", nullable=False)
    last_reviewed = Column(String(30), nullable=True)
    checksum_sha256 = Column(String(64), nullable=True)
    references_json = Column(Text, nullable=True)

    # Monetization via Credits
    is_paid = Column(Boolean, default=False, nullable=False, index=True)
    credit_cost = Column(Integer, default=0, nullable=False)  # e.g. 0, 49, 99 credits

    # UI Badges
    badge_text = Column(String(50), nullable=True)  # "NEW", "FREE", "PREMIUM", "POPULAR"
    badge_color = Column(String(50), default="purple", nullable=False)  # "purple", "green", "blue", "amber"

    # Visibility and ordering
    is_published = Column(Boolean, default=True, nullable=False, index=True)
    display_order = Column(Integer, default=0, nullable=False)

    # Usage metrics
    downloads_count = Column(Integer, default=0, nullable=False)
    views_count = Column(Integer, default=0, nullable=False)

    # Created by (Super Admin / Admin / Teacher)
    created_by_id = Column(String(36), ForeignKey("users.id"), nullable=True)
    created_by = relationship("User")

    # Unlocks & Bookmarks relationships
    unlocks = relationship("StudyMaterialUnlock", back_populates="material", cascade="all, delete-orphan")
    bookmarks = relationship("StudyMaterialBookmark", back_populates="material", cascade="all, delete-orphan")


class StudyMaterialUnlock(TimeStampedModel):
    __tablename__ = "study_material_unlocks"

    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    material_id = Column(String(36), ForeignKey("study_materials.id"), nullable=False, index=True)
    credits_spent = Column(Integer, default=0, nullable=False)
    unlocked_at = Column(String(50), nullable=True)

    user = relationship("User")
    material = relationship("StudyMaterial", back_populates="unlocks")


class StudyMaterialBookmark(TimeStampedModel):
    __tablename__ = "study_material_bookmarks"
    __table_args__ = (UniqueConstraint("user_id", "material_id", name="uq_study_bookmark_user_mat"),)

    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    material_id = Column(String(36), ForeignKey("study_materials.id"), nullable=False, index=True)

    user = relationship("User")
    material = relationship("StudyMaterial", back_populates="bookmarks")
