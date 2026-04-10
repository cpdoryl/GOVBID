"""
Organization Model
Represents companies and their subscription details
"""

from sqlalchemy import Column, String, Integer, Boolean, DateTime, Numeric, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import BaseModel


class Organization(BaseModel):
    """
    Organization (company) model
    Represents a government contractor or vendor company
    """
    __tablename__ = "organizations"

    # Company Info
    name = Column(String(255), unique=True, nullable=False, index=True)
    gst_number = Column(String(20), unique=True, nullable=True, index=True)
    pan_number = Column(String(20), nullable=True)
    cin_number = Column(String(21), nullable=True)  # Corporate Identification Number

    # License & Classification
    license_grade = Column(
        String(50),
        nullable=False,
        index=True,
    )  # Super Grade, 1st Grade, 2nd Grade, etc.
    company_type = Column(String(50), nullable=True)  # EPC, Contractor, Supplier, etc.

    # Contact Info
    email = Column(String(255), nullable=False, index=True)
    phone = Column(String(20), nullable=True)
    website = Column(String(255), nullable=True)
    address = Column(Text, nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    pin_code = Column(String(10), nullable=True)

    # Financial Info
    annual_turnover = Column(Numeric(15, 2), nullable=True)  # In INR
    working_capital = Column(Numeric(15, 2), nullable=True)

    # Subscription & Status
    subscription_plan = Column(
        String(50),
        default="free",
        nullable=False,
    )  # free, starter, professional, enterprise
    subscription_start_date = Column(DateTime, nullable=True)
    subscription_end_date = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True, index=True)
    is_verified = Column(Boolean, default=False)

    # Debarment Info
    is_debarred = Column(Boolean, default=False, index=True)
    debarment_reason = Column(Text, nullable=True)
    debarment_until = Column(DateTime, nullable=True)

    # Relationships
    users = relationship("User", back_populates="organization", cascade="all, delete-orphan")
    vendor_profile = relationship(
        "VendorProfile",
        back_populates="organization",
        uselist=False,
        cascade="all, delete-orphan",
    )
    bids = relationship("Bid", back_populates="organization", cascade="all, delete-orphan")
    documents = relationship(
        "VendorDocument",
        back_populates="organization",
        cascade="all, delete-orphan",
    )
    analytics = relationship(
        "AnalyticsDaily",
        back_populates="organization",
        cascade="all, delete-orphan",
    )
    pricing_strategy = relationship(
        "PricingStrategy",
        back_populates="organization",
        uselist=False,
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Organization(name={self.name}, license_grade={self.license_grade})>"

    @property
    def is_subscription_active(self) -> bool:
        """Check if subscription is currently active"""
        if not self.subscription_end_date:
            return False
        return datetime.utcnow() < self.subscription_end_date


class PricingStrategy(BaseModel):
    """
    Pricing strategy for an organization
    Defines how the org wants to price their bids
    """
    __tablename__ = "pricing_strategies"

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, unique=True, index=True)

    # Strategy Type
    strategy_type = Column(
        String(50),
        default="market_based",
        nullable=False,
    )  # market_based, cost_plus, competitive, custom

    # Markup/Margin Config
    default_markup_percent = Column(Numeric(5, 2), default=15.00, nullable=False)  # Default 15%
    min_margin_percent = Column(Numeric(5, 2), default=5.00, nullable=False)
    max_margin_percent = Column(Numeric(5, 2), default=30.00, nullable=False)

    # Category-Specific Settings
    category_overrides = Column(String(2000), nullable=True)  # JSON string of category-specific overrides

    # Relationships
    organization = relationship("Organization", back_populates="pricing_strategy")

    def __repr__(self) -> str:
        return f"<PricingStrategy(organization_id={self.organization_id}, strategy={self.strategy_type})>"
