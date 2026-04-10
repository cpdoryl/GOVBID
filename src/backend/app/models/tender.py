"""
Tender Model
Represents government tenders and their specifications
"""

from sqlalchemy import Column, String, Integer, DateTime, Boolean, Text, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import BaseModel


class Tender(BaseModel):
    """
    Government tender model
    Stores tender details, specifications, and eligibility criteria
    """
    __tablename__ = "tenders"

    # Tender Identification
    tender_id = Column(String(100), unique=True, index=True, nullable=False)
    title = Column(String(500), nullable=False, index=True)
    description = Column(Text, nullable=True)

    # Portal & Source
    source_portal = Column(String(50), nullable=False, index=True)  # GeM, KPTCL, UPNISHAD, etc.
    portal_url = Column(String(500), nullable=True)
    reference_number = Column(String(100), nullable=True, index=True)

    # Category & Classification
    category = Column(String(100), nullable=False, index=True)  # UNSPSC category
    sub_category = Column(String(100), nullable=True)
    equipment_type = Column(String(100), nullable=True)  # Transformer, Breaker, etc.

    # Technical Specifications
    technical_specs = Column(Text, nullable=True)  # JSON: detailed specs
    voltage_level = Column(String(20), nullable=True)  # 110kV, 66kV, etc.
    power_rating = Column(String(50), nullable=True)  # e.g., "100 MVA"
    quantity = Column(Integer, nullable=True)

    # Financial
    estimated_value = Column(Numeric(15, 2), nullable=True)  # In INR
    tender_value_currency = Column(String(10), default="INR", nullable=False)

    # Eligibility Criteria
    min_turnover = Column(Numeric(15, 2), nullable=True)  # Required annual turnover
    min_experience_years = Column(Integer, nullable=True)
    required_certifications = Column(Text, nullable=True)  # JSON list
    required_licenses = Column(String(200), nullable=True)

    # Timeline
    issue_date = Column(DateTime, nullable=True)
    bid_submission_start_date = Column(DateTime, nullable=True)
    bid_submission_end_date = Column(DateTime, nullable=False, index=True)
    bid_opening_date = Column(DateTime, nullable=True)
    tender_completion_date = Column(DateTime, nullable=True)

    # Status
    status = Column(
        String(50),
        default="open",
        nullable=False,
        index=True,
    )  # open, closed, completed, cancelled, awaiting_result
    is_active = Column(Boolean, default=True, index=True)

    # Additional Info
    contact_person = Column(String(100), nullable=True)
    contact_email = Column(String(255), nullable=True)
    contact_phone = Column(String(20), nullable=True)
    documents = Column(Text, nullable=True)  # JSON: list of attached documents

    # Relationships
    specifications = relationship(
        "TenderSpecification",
        back_populates="tender",
        cascade="all, delete-orphan",
    )
    bids = relationship("Bid", back_populates="tender", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Tender(tender_id={self.tender_id}, status={self.status})>"

    @property
    def is_bidding_open(self) -> bool:
        """Check if bidding is currently open"""
        now = datetime.utcnow()
        return (
            self.status == "open"
            and self.is_active
            and self.bid_submission_start_date <= now <= self.bid_submission_end_date
        )


class TenderSpecification(BaseModel):
    """
    Detailed specifications for a tender
    Breaks down technical requirements, delivery, inspection, etc.
    """
    __tablename__ = "tender_specifications"

    tender_id = Column(Integer, ForeignKey("tenders.id"), nullable=False, index=True)

    # Specification Details
    spec_type = Column(String(100), nullable=False)  # Technical, Commercial, Quality, Delivery, etc.
    spec_key = Column(String(100), nullable=False)
    spec_value = Column(Text, nullable=False)
    unit = Column(String(50), nullable=True)
    quantity = Column(String(100), nullable=True)

    # Relationships
    tender = relationship("Tender", back_populates="specifications")

    def __repr__(self) -> str:
        return f"<TenderSpecification(tender_id={self.tender_id}, spec_type={self.spec_type})>"
