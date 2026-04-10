"""
User Model
Handles user accounts, authentication, and RBAC
"""

from sqlalchemy import Column, String, Integer, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.models.base import BaseModel


class User(BaseModel):
    """
    User account model
    Represents an individual user in the system

    Roles:
    - admin: Full system access, can manage organizations and users
    - bid_manager: Can create, manage, and submit bids
    - finance: Can review finances and pricing strategies
    - approver: Can approve bids before submission
    - viewer: Read-only access to bids and tenders
    """
    __tablename__ = "users"

    # Basic Info
    email = Column(String(255), unique=True, index=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=True)

    # Authentication
    hashed_password = Column(String(255), nullable=False)

    # Organization & Role
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)
    role = Column(
        String(50),
        default="viewer",
        nullable=False,
        index=True,
    )  # admin, bid_manager, finance, approver, viewer

    # Status
    is_active = Column(Boolean, default=True, index=True)
    is_verified = Column(Boolean, default=False)

    # MFA
    mfa_enabled = Column(Boolean, default=False)
    mfa_secret = Column(String(255), nullable=True)

    # Relationships
    organization = relationship("Organization", back_populates="users")
    bids = relationship("Bid", back_populates="created_by_user")
    approvals = relationship("BidApproval", back_populates="approver")

    def __repr__(self) -> str:
        return f"<User(email={self.email}, organization_id={self.organization_id}, role={self.role})>"

    @property
    def full_name(self) -> str:
        """Return user's full name"""
        return f"{self.first_name} {self.last_name}"
