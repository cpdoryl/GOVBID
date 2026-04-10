"""
FastAPI dependencies
Used for dependency injection in route handlers
"""

from typing import Generator, Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_token
from app.models.user import User


# HTTP Bearer security scheme
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> User:
    """
    Get currently authenticated user from JWT token
    Raises HTTPException 401 if token invalid or user not found
    Usage:
        @app.get("/users/me")
        def get_me(current_user: User = Depends(get_current_user)):
            return current_user
    """
    token = credentials.credentials

    # Verify token
    payload = verify_token(token, token_type="access")
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
        )

    # Get user from database
    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive",
        )

    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Get currently authenticated active user
    Additional check beyond get_current_user
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive",
        )
    return current_user


async def get_current_admin_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Get currently authenticated admin user
    Raises HTTPException 403 if user is not admin
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return current_user


async def get_current_bid_manager(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Get currently authenticated bid manager user
    Raises HTTPException 403 if user doesn't have bid_manager role
    """
    allowed_roles = ["admin", "bid_manager"]
    if current_user.role not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bid manager access required",
        )
    return current_user


async def get_optional_user(
    credentials: Optional[HTTPAuthCredentials] = Depends(security),
    db: Session = Depends(get_db),
) -> Optional[User]:
    """
    Get currently authenticated user if token provided, otherwise None
    Allows public endpoints to optionally identify authenticated users
    """
    if not credentials:
        return None

    token = credentials.credentials
    payload = verify_token(token, token_type="access")
    if not payload:
        return None

    user_id = payload.get("sub")
    if not user_id:
        return None

    user = db.query(User).filter(User.id == int(user_id)).first()
    return user if user and user.is_active else None


# RBAC Role Checker
ROLE_HIERARCHY = {
    "admin": ["admin"],
    "bid_manager": ["bid_manager", "finance", "approver", "viewer"],
    "finance": ["finance", "approver", "viewer"],
    "approver": ["approver", "viewer"],
    "viewer": ["viewer"],
}


def require_role(*roles: str):
    """
    Factory function to create role-based access control dependency
    Usage:
        @app.delete("/bids/{bid_id}")
        def delete_bid(
            bid_id: int,
            current_user: User = Depends(require_role("admin", "bid_manager")),
        ):
            return {"deleted": bid_id}
    """
    async def check_role(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"This action requires one of these roles: {', '.join(roles)}",
            )
        return current_user

    return check_role
