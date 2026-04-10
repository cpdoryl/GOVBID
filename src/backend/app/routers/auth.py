"""
Authentication Router
Handles user registration, login, token refresh, and password management
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user, get_optional_user
from app.models.user import User
from app.schemas.auth import (
    UserRegister,
    UserLogin,
    UserResponse,
    TokenResponse,
    RefreshTokenRequest,
    AuthResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=AuthResponse, status_code=201)
async def register(
    user_data: UserRegister,
    db: Session = Depends(get_db),
):
    """
    Register a new user and create organization

    Creates:
    1. Organization (if not exists)
    2. User account (role: admin)
    3. Returns JWT tokens

    Required fields:
    - email: Valid email address
    - password: Minimum 8 characters
    - first_name, last_name
    - organization_name: Must be unique
    - license_grade: Super Grade, 1st Grade, etc.
    """
    # Validate password confirmation
    if len(user_data.password) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be at least 8 characters",
        )

    # Register user
    success, message, user = AuthService.register_user(db, user_data)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message,
        )

    # Generate tokens
    tokens = AuthService.get_tokens_for_user(user)

    return AuthResponse(
        success=True,
        message=message,
        user=UserResponse.model_validate(user),
        tokens=TokenResponse(**tokens),
    )


@router.post("/login", response_model=AuthResponse)
async def login(
    credentials: UserLogin,
    db: Session = Depends(get_db),
):
    """
    Login user with email and password
    Returns JWT access token (24h) and refresh token (7d)

    Usage:
    1. POST /auth/login with email + password
    2. Receive access_token and refresh_token
    3. Use access_token in Authorization header: Bearer <token>
    4. When access token expires, use refresh_token to get new one
    """
    success, message, user = AuthService.login_user(db, credentials)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=message,
        )

    # Generate tokens
    tokens = AuthService.get_tokens_for_user(user)

    return AuthResponse(
        success=True,
        message=message,
        user=UserResponse.model_validate(user),
        tokens=TokenResponse(**tokens),
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(request: RefreshTokenRequest):
    """
    Get new access token using refresh token

    Access tokens expire in 24 hours.
    Use this endpoint to get a new access token without re-logging in.
    Refresh token is valid for 7 days.
    """
    is_valid, payload = AuthService.verify_refresh_token(request.refresh_token)

    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        )

    # Get new access token
    success, new_access_token = AuthService.get_new_access_token(
        request.refresh_token
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Failed to refresh token",
        )

    return TokenResponse(
        access_token=new_access_token,
        refresh_token=request.refresh_token,
        expires_in=24 * 60 * 60,  # 24 hours
    )


@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    """
    Logout current user

    In JWT-based auth, logout is client-side (delete tokens).
    This endpoint confirms logout and can be used for audit logging.
    """
    return {
        "success": True,
        "message": "Logged out successfully",
        "user_id": current_user.id,
    }


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Get current authenticated user's information
    Requires valid JWT access token in Authorization header
    """
    return UserResponse.model_validate(current_user)


@router.put("/password")
async def change_password(
    old_password: str,
    new_password: str,
    confirm_password: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Change password for current user

    Requires:
    - old_password: Current password (must be correct)
    - new_password: New password (min 8 chars)
    - confirm_password: Must match new_password
    """
    if new_password != confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passwords do not match",
        )

    if len(new_password) < 8:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be at least 8 characters",
        )

    success, message = AuthService.change_password(
        db,
        current_user,
        old_password,
        new_password,
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message,
        )

    return {
        "success": True,
        "message": message,
    }


@router.get("/health", tags=["Health"])
async def auth_health_check():
    """
    Health check for auth service
    Can be called without authentication
    """
    return {
        "status": "ok",
        "service": "auth",
    }
