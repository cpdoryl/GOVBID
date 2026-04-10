"""
Analytics & Audit Models
Tracks KPIs, system activity, and audit logs
"""

from sqlalchemy import Column, String, Integer, DateTime, Float, Numeric, Text, ForeignKey, Boolean, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import BaseModel


class AnalyticsDaily(BaseModel):
    """
    Daily analytics snapshot for an organization
    Tracks KPIs and metrics per day
    """
    __tablename__ = "analytics_daily"

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)
    date = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Tender Metrics
    tenders_tracked = Column(Integer, default=0)
    tenders_eligible = Column(Integer, default=0)
    tenders_bid = Column(Integer, default=0)

    # Bid Metrics
    bids_created = Column(Integer, default=0)
    bids_submitted = Column(Integer, default=0)
    bids_won = Column(Integer, default=0)
    bids_lost = Column(Integer, default=0)

    # Financial Metrics
    total_bid_value_submitted = Column(Numeric(15, 2), default=0.00)  # INR
    total_value_won = Column(Numeric(15, 2), default=0.00)  # INR
    win_rate_percent = Column(Float, default=0.0)  # 0-100%

    # Quality Metrics
    average_bid_quality_score = Column(Float, default=0.0)  # 0-100
    compliance_pass_rate = Column(Float, default=0.0)  # 0-100%
    average_approval_time_hours = Column(Float, default=0.0)

    # AI/Cost Metrics
    ai_bids_generated = Column(Integer, default=0)
    tokens_used = Column(Integer, default=0)  # For cost tracking
    estimated_ai_cost = Column(Numeric(10, 2), default=0.00)  # INR
    cost_per_bid = Column(Numeric(8, 2), default=0.00)  # INR

    # Relationships
    organization = relationship("Organization", back_populates="analytics")

    def __repr__(self) -> str:
        return f"<AnalyticsDaily(org_id={self.organization_id}, date={self.date.date()})>"


class AuditLog(BaseModel):
    """
    Audit trail for all system activities
    Tracks who did what, when, and why
    """
    __tablename__ = "audit_logs"

    # User & Organization
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True)

    # Action Details
    action = Column(String(100), nullable=False, index=True)  # create, update, delete, submit, approve, etc.
    resource_type = Column(String(100), nullable=False, index=True)  # Bid, Tender, User, Organization, etc.
    resource_id = Column(Integer, nullable=True)  # ID of the resource being acted upon
    resource_name = Column(String(500), nullable=True)  # Human-readable name

    # Changes
    old_values = Column(JSON, nullable=True)  # Previous state (for updates)
    new_values = Column(JSON, nullable=True)  # New state (for updates)
    description = Column(Text, nullable=True)  # Human-readable description

    # Technical Details
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(String(500), nullable=True)
    status = Column(String(50), default="success")  # success, failure

    # Related Context
    related_resource_id = Column(Integer, nullable=True)
    related_resource_type = Column(String(100), nullable=True)

    # Relationships
    organization = relationship("Organization")
    user = relationship("User")

    def __repr__(self) -> str:
        return f"<AuditLog(action={self.action}, resource={self.resource_type}:{self.resource_id})>"

    @property
    def timestamp(self) -> datetime:
        """Get creation timestamp"""
        return self.created_at


class SystemMetrics(BaseModel):
    """
    System-level metrics (not organization-specific)
    """
    __tablename__ = "system_metrics"

    # Date & Time
    metric_date = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Platform Metrics
    total_organizations = Column(Integer, default=0)
    active_organizations = Column(Integer, default=0)
    total_users = Column(Integer, default=0)
    active_users = Column(Integer, default=0)

    # Tender Metrics
    total_tenders_tracked = Column(Integer, default=0)
    new_tenders_today = Column(Integer, default=0)

    # Bid Metrics
    total_bids_created = Column(Integer, default=0)
    total_bids_submitted = Column(Integer, default=0)
    platform_win_rate_percent = Column(Float, default=0.0)

    # API Usage
    api_calls_total = Column(Integer, default=0)
    ai_api_calls = Column(Integer, default=0)
    average_response_time_ms = Column(Float, default=0.0)

    # Cost Metrics
    total_tokens_used = Column(Integer, default=0)
    total_cost_incurred = Column(Numeric(12, 2), default=0.00)  # INR
    average_cost_per_bid = Column(Numeric(8, 2), default=0.00)

    # Reliability
    api_uptime_percent = Column(Float, default=100.0)
    error_rate_percent = Column(Float, default=0.0)

    def __repr__(self) -> str:
        return f"<SystemMetrics(date={self.metric_date.date()})>"
