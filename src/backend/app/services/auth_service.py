"""
Authentication service
Business logic for user registration, login, and token management
"""

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import Optional, Tuple
from datetime import datetime

from app.models.user import User
from app.models.organization import Organization
from app.core.security import (
    hash_password,
    verify_password,
    create_tokens,
    verify_token,
    refresh_access_token,
)
from app.schemas.auth import (
    UserRegister,
    UserLogin,
    UserResponse,
)


class AuthService:
    """Service for authentication operations"""

    @staticmethod
    def register_user(
        db: Session,
        user_data: UserRegister,
    ) -> Tuple[bool, str, Optional[User]]:
        """
        Register a new user and create organization
        Returns: (success, message, user_or_none)
        """
        try:
            # Check if user already exists
            existing_user = db.query(User).filter(
                User.email == user_data.email.lower()
            ).first()
            if existing_user:
                return False, "Email already registered", None

            # Check if organization already exists
            existing_org = db.query(Organization).filter(
                Organization.name == user_data.organization_name
            ).first()
            if existing_org:
                return False, "Organization name already exists", None

            # Create organization
            organization = Organization(
                name=user_data.organization_name,
                email=user_data.email,
                phone=user_data.phone,
                license_grade=user_data.license_grade,
                subscription_plan="free",
            )
            db.add(organization)
            db.flush()  # Get organization ID

            # Create user
            user = User(
                email=user_data.email.lower(),
                first_name=user_data.first_name,
                last_name=user_data.last_name,
                phone=user_data.phone,
                hashed_password=hash_password(user_data.password),
                organization_id=organization.id,
                role="admin",  # First user of organization is admin
                is_active=True,
            )
            db.add(user)
            db.commit()
            db.refresh(user)

            return True, "Registration successful", user

        except IntegrityError as e:
            db.rollback()
            return False, "Database error during registration", None
        except Exception as e:
            db.rollback()
            return False, f"Registration failed: {str(e)}", None

    @staticmethod
    def login_user(
        db: Session,
        credentials: UserLogin,
    ) -> Tuple[bool, str, Optional[User]]:
        """
        Authenticate user and return user object
        Returns: (success, message, user_or_none)
        """
        try:
            # Find user by email
            user = db.query(User).filter(
                User.email == credentials.email.lower()
            ).first()

            if not user:
                return False, "Invalid email or password", None

            # Verify password
            if not verify_password(credentials.password, user.hashed_password):
                return False, "Invalid email or password", None

            # Check if user is active
            if not user.is_active:
                return False, "User account is inactive", None

            return True, "Login successful", user

        except Exception as e:
            return False, f"Login failed: {str(e)}", None

    @staticmethod
    def get_tokens_for_user(user: User) -> dict:
        """
        Generate access and refresh tokens for a user
        Returns: {access_token, refresh_token, token_type}
        """
        tokens = create_tokens(user.id, user.email)
        tokens["expires_in"] = 24 * 60 * 60  # 24 hours in seconds
        return tokens

    @staticmethod
    def verify_refresh_token(refresh_token: str) -> Tuple[bool, Optional[dict]]:
        """
        Verify refresh token and return payload
        Returns: (is_valid, payload_or_none)
        """
        payload = verify_token(refresh_token, token_type="refresh")
        if not payload:
            return False, None
        return True, payload

    @staticmethod
    def get_new_access_token(refresh_token: str) -> Tuple[bool, Optional[str]]:
        """
        Get new access token from refresh token
        Returns: (success, token_or_none)
        """
        new_token = refresh_access_token(refresh_token)
        if not new_token:
            return False, None
        return True, new_token

    @staticmethod
    def change_password(
        db: Session,
        user: User,
        old_password: str,
        new_password: str,
    ) -> Tuple[bool, str]:
        """
        Change user password
        Returns: (success, message)
        """
        try:
            # Verify old password
            if not verify_password(old_password, user.hashed_password):
                return False, "Current password is incorrect"

            # Update password
            user.hashed_password = hash_password(new_password)
            db.commit()

            return True, "Password changed successfully"

        except Exception as e:
            db.rollback()
            return False, f"Password change failed: {str(e)}"

    @staticmethod
    def reset_password(
        db: Session,
        user: User,
        new_password: str,
    ) -> Tuple[bool, str]:
        """
        Reset user password (admin action)
        Returns: (success, message)
        """
        try:
            user.hashed_password = hash_password(new_password)
            db.commit()
            return True, "Password reset successful"
        except Exception as e:
            db.rollback()
            return False, f"Password reset failed: {str(e)}"
