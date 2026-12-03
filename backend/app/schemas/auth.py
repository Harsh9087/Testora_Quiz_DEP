from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from typing import Optional
from datetime import datetime

class UserLogin(BaseModel):
    email: str
    password: str
    role: Optional[str] = None

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: str  # "teacher", "student"
    institution_id: Optional[str] = None

    @field_validator("password")
    @classmethod
    def validate_password_length(cls, v: str) -> str:
        if len(v.strip()) < 8:
            raise ValueError("Password must be at least 8 characters long")
        return v

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    role: str
    full_name: str
    workspace_id: Optional[str] = None
    workspace_name: Optional[str] = None
    avatar_url: Optional[str] = None
    is_new_user: Optional[bool] = None

class PasswordChange(BaseModel):
    old_password: str
    new_password: str

    @field_validator("new_password")
    @classmethod
    def validate_new_password_length(cls, v: str) -> str:
        if len(v.strip()) < 8:
            raise ValueError("New password must be at least 8 characters long")
        return v

class UserProfile(BaseModel):
    id: str
    email: EmailStr
    full_name: str
    role: str
    institution_id: Optional[str] = None
    avatar_url: Optional[str] = None
    credits_balance: int = 0
    bonus_credits: int = 0
    bonus_days_remaining: int = 0
    bonus_credits_expires_at: Optional[datetime] = None
    institution_name: Optional[str] = None
    department_name: Optional[str] = None
    department: Optional[str] = None
    roll_number: Optional[str] = None
    division: Optional[str] = None
    class_name: Optional[str] = None
    section: Optional[str] = None
    batch: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = "active"
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class UpdateProfileRequest(BaseModel):
    full_name: Optional[str] = None
    avatar_url: Optional[str] = None
    institution_name: Optional[str] = None
    department: Optional[str] = None
    class_name: Optional[str] = None
    section: Optional[str] = None
    batch: Optional[str] = None
    phone: Optional[str] = None


class GoogleAuthPayload(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None
    google_id: Optional[str] = None
    token: Optional[str] = None
    role: Optional[str] = "teacher"

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str

    @field_validator("new_password")
    @classmethod
    def validate_password_length(cls, v: str) -> str:
        if len(v.strip()) < 8:
            raise ValueError("New password must be at least 8 characters long")
        return v
