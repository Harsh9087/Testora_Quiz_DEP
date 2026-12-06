"""
Community & Classroom Ecosystem Models:
  - Classroom: Teacher-managed collaborative group linked to StudentDirectory, Subject/Institution, Workspace
  - ClassroomMember: Verified student/teacher membership + last_read_at unread cursor + mute/status
  - ClassroomAnnouncement: Pinned or formal academic updates + acknowledgment tracking
  - ClassroomResource: Shared Study Material, Question Bank Set, Mock Test, or Exam link card (by ID reference, zero file duplication, preserves payment rules)
  - ClassroomAssignment: Teacher-assigned Study Note / QB Set / Mock Test / Exam / Custom Task with due dates
  - ClassroomAssignmentSubmission: Student progress, completion state, score link & teacher review feedback
  - ClassroomMessage: Real-time + persistent group messages, replies, mentions, attachments, soft-edit/delete
  - ClassroomMessageReaction: Emoji reactions per message per user
  - ClassroomMessageReport: Student/Teacher moderation abuse reports for Admin review
"""
from __future__ import annotations

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from app.models.base import TimeStampedModel


class Classroom(TimeStampedModel):
    __tablename__ = "classrooms"

    name = Column(String(255), nullable=False)
    code = Column(String(24), unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)
    subject_name = Column(String(255), nullable=True)
    department_name = Column(String(255), nullable=True)
    semester_batch = Column(String(120), nullable=True)
    cover_color = Column(String(32), default="indigo", nullable=False)

    workspace_id = Column(String(36), ForeignKey("workspaces.id"), nullable=False, index=True)
    institution_id = Column(String(36), ForeignKey("institutions.id"), nullable=True, index=True)
    teacher_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    directory_id = Column(String(36), ForeignKey("student_directories.id"), nullable=True, index=True)

    # Permissions & Modes: all_members | announcements_only | read_only
    chat_mode = Column(String(40), default="all_members", nullable=False)
    allow_student_attachments = Column(Boolean, default=True, nullable=False)
    is_archived = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    last_activity_at = Column(DateTime(timezone=True), nullable=True)

    workspace = relationship("Workspace")
    teacher = relationship("User", foreign_keys=[teacher_id])
    directory = relationship("StudentDirectory")
    members = relationship("ClassroomMember", back_populates="classroom", cascade="all, delete-orphan")
    messages = relationship("ClassroomMessage", back_populates="classroom", cascade="all, delete-orphan")
    resources = relationship("ClassroomResource", back_populates="classroom", cascade="all, delete-orphan")
    announcements = relationship("ClassroomAnnouncement", back_populates="classroom", cascade="all, delete-orphan")
    assignments = relationship("ClassroomAssignment", back_populates="classroom", cascade="all, delete-orphan")


class ClassroomMember(TimeStampedModel):
    __tablename__ = "classroom_members"
    __table_args__ = (
        UniqueConstraint("classroom_id", "user_id", name="uq_classroom_member_user"),
        Index("ix_classroom_member_email", "classroom_id", "member_email"),
    )

    classroom_id = Column(String(36), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=True, index=True)
    directory_student_id = Column(String(36), ForeignKey("directory_students.id"), nullable=True)

    member_name = Column(String(255), nullable=False)
    member_email = Column(String(255), nullable=True)
    roll_number = Column(String(100), nullable=True)
    role_in_classroom = Column(String(40), default="student", nullable=False)  # teacher | co_teacher | student
    invite_status = Column(String(32), default="active", nullable=False)  # active | pending_signup | removed
    last_read_at = Column(DateTime(timezone=True), nullable=True)
    is_muted = Column(Boolean, default=False, nullable=False)

    classroom = relationship("Classroom", back_populates="members")
    user = relationship("User", foreign_keys=[user_id])


class ClassroomAnnouncement(TimeStampedModel):
    __tablename__ = "classroom_announcements"
    __table_args__ = (
        Index("ix_classroom_announcements_feed", "classroom_id", "is_pinned", "created_at"),
    )

    classroom_id = Column(String(36), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    author_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    priority = Column(String(32), default="normal", nullable=False)  # normal | important | urgent
    is_pinned = Column(Boolean, default=False, nullable=False)
    linked_resource_type = Column(String(40), nullable=True)  # study_material | question_bank_set | mock_test | exam
    linked_resource_id = Column(String(36), nullable=True)

    classroom = relationship("Classroom", back_populates="announcements")
    author = relationship("User")


class ClassroomResource(TimeStampedModel):
    __tablename__ = "classroom_resources"
    __table_args__ = (
        Index("ix_classroom_resources_lookup", "classroom_id", "resource_type", "created_at"),
    )

    classroom_id = Column(String(36), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    shared_by_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    resource_type = Column(String(40), nullable=False)  # study_material | question_bank_set | mock_test | exam | custom_file
    resource_id = Column(String(64), nullable=False)
    title_snapshot = Column(String(255), nullable=False)
    subtitle_snapshot = Column(String(255), nullable=True)
    note = Column(Text, nullable=True)
    file_url = Column(String(500), nullable=True)
    is_pinned = Column(Boolean, default=False, nullable=False)

    classroom = relationship("Classroom", back_populates="resources")
    shared_by = relationship("User")


class ClassroomAssignment(TimeStampedModel):
    __tablename__ = "classroom_assignments"
    __table_args__ = (
        Index("ix_classroom_assignments_due", "classroom_id", "due_at"),
    )

    classroom_id = Column(String(36), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    created_by_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    instructions = Column(Text, nullable=True)
    task_type = Column(String(40), default="study_note", nullable=False)  # study_note | question_bank_set | mock_test | exam | custom
    linked_resource_id = Column(String(64), nullable=True)
    due_at = Column(DateTime(timezone=True), nullable=True)
    max_points = Column(Integer, default=100, nullable=False)
    target_member_ids_json = Column(Text, nullable=True)  # NULL => assigned to all active classroom students
    is_published = Column(Boolean, default=True, nullable=False)

    classroom = relationship("Classroom", back_populates="assignments")
    creator = relationship("User")
    submissions = relationship("ClassroomAssignmentSubmission", back_populates="assignment", cascade="all, delete-orphan")


class ClassroomAssignmentSubmission(TimeStampedModel):
    __tablename__ = "classroom_assignment_submissions"
    __table_args__ = (
        UniqueConstraint("assignment_id", "student_user_id", name="uq_classroom_assignment_student"),
    )

    assignment_id = Column(String(36), ForeignKey("classroom_assignments.id", ondelete="CASCADE"), nullable=False, index=True)
    student_user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    status = Column(String(32), default="completed", nullable=False)  # pending | completed | reviewed
    response_text = Column(Text, nullable=True)
    attachment_url = Column(String(500), nullable=True)
    score = Column(Float, nullable=True)
    teacher_feedback = Column(Text, nullable=True)
    submitted_at = Column(DateTime(timezone=True), nullable=True)

    assignment = relationship("ClassroomAssignment", back_populates="submissions")
    student = relationship("User")


class ClassroomMessage(TimeStampedModel):
    __tablename__ = "classroom_messages"
    __table_args__ = (
        Index("ix_classroom_messages_timeline", "classroom_id", "created_at"),
    )

    classroom_id = Column(String(36), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    sender_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    message_type = Column(String(40), default="text", nullable=False)  # text | resource_card | announcement_card | assignment_card | file | system
    content = Column(Text, nullable=False)
    reply_to_message_id = Column(String(36), ForeignKey("classroom_messages.id"), nullable=True)

    # Rich Card / Attachment metadata
    attached_resource_type = Column(String(40), nullable=True)
    attached_resource_id = Column(String(64), nullable=True)
    attached_meta_json = Column(Text, nullable=True)
    attachment_url = Column(String(500), nullable=True)
    attachment_name = Column(String(255), nullable=True)

    is_pinned = Column(Boolean, default=False, nullable=False)
    is_edited = Column(Boolean, default=False, nullable=False)
    edited_at = Column(DateTime(timezone=True), nullable=True)
    moderation_hidden = Column(Boolean, default=False, nullable=False)

    classroom = relationship("Classroom", back_populates="messages")
    sender = relationship("User")
    reply_to = relationship("ClassroomMessage", remote_side="ClassroomMessage.id")
    reactions = relationship("ClassroomMessageReaction", back_populates="message", cascade="all, delete-orphan")


class ClassroomMessageReaction(TimeStampedModel):
    __tablename__ = "classroom_message_reactions"
    __table_args__ = (
        UniqueConstraint("message_id", "user_id", "emoji", name="uq_classroom_msg_reaction"),
    )

    message_id = Column(String(36), ForeignKey("classroom_messages.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    emoji = Column(String(16), nullable=False)

    message = relationship("ClassroomMessage", back_populates="reactions")
    user = relationship("User")


class ClassroomMessageReport(TimeStampedModel):
    __tablename__ = "classroom_message_reports"

    classroom_id = Column(String(36), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False, index=True)
    message_id = Column(String(36), ForeignKey("classroom_messages.id", ondelete="CASCADE"), nullable=False, index=True)
    reporter_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    reason = Column(Text, nullable=False)
    status = Column(String(32), default="open", nullable=False)  # open | resolved | dismissed
    reviewed_by_id = Column(String(36), ForeignKey("users.id"), nullable=True)
    resolution_note = Column(Text, nullable=True)
