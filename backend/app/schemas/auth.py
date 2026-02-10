"""
인증 관련 Pydantic 스키마
로그인 요청/응답, 토큰 스키마 정의
"""
from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """로그인 요청 스키마"""
    username_or_email: str = Field(..., min_length=3, description="사용자명 또는 이메일")
    password: str = Field(..., min_length=6, description="비밀번호")


class TokenResponse(BaseModel):
    """JWT 토큰 응답 스키마"""
    access_token: str = Field(..., description="JWT 액세스 토큰")
    token_type: str = Field(default="bearer", description="토큰 타입")
