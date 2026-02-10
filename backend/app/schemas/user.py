from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    """회원가입 시 사용하는 스키마"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserResponse(BaseModel):
    """API 응답용 스키마 (비밀번호 제외)"""
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


class UserInDB(UserResponse):
    """내부 사용 스키마 (hashed_password 포함)"""
    hashed_password: str
