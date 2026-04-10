"""
Pydantic schemas for authentication endpoints
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class UserBase(BaseModel):
    """Base user schema with common fields"""
    email: EmailStr
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    phone: Optional[str] = None


class UserRegister(UserBase):
    """User registration request"""
    password: str = Field(..., min_length=8, max_length=100)
    organization_name: str = Field(..., min_length=1, max_length=255)
    license_grade: str = Field(..., description="Super Grade, 1st Grade, 2nd Grade, etc.")


class UserLogin(BaseModel):
    """User login request"""
    email: EmailStr
    password: str


class UserResponse(UserBase):
    """User response (without password)"""
    id: int
    role: str
    is_active: bool
    is_verified: bool

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """JWT token response"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int = Field(..., description="Access token expiration in seconds")


class RefreshTokenRequest(BaseModel):
    """Refresh token request"""
    refresh_token: str


class PasswordChangeRequest(BaseModel):
    """Password change request"""
    old_password: str
    new_password: str = Field(..., min_length=8, max_length=100)
    confirm_password: str


class PasswordResetRequest(BaseModel):
    """Password reset request (forgot password)"""
    email: EmailStr


class PasswordResetConfirm(BaseModel):
    """Password reset confirmation with token"""
    token: str
    new_password: str = Field(..., min_length=8, max_length=100)
    confirm_password: str


class AuthResponse(BaseModel):
    """Response from auth endpoints"""
    success: bool
    message: str
    user: Optional[UserResponse] = None
    tokens: Optional[TokenResponse] = None
