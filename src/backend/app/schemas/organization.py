"""
Pydantic schemas for organization endpoints
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class VendorProfileSchema(BaseModel):
    """Vendor capabilities schema"""
    max_voltage_level: str = Field(..., description="110kV, 66kV, 33kV, 11kV")
    min_voltage_level: str = Field(default="11kV")
    max_power_capacity_mva: Optional[float] = None
    equipment_experience: Optional[str] = None  # JSON string
    total_employees: Optional[int] = None
    iso_certified: bool = False
    iso_standards: Optional[str] = None

    class Config:
        from_attributes = True


class OrganizationBase(BaseModel):
    """Base organization schema"""
    name: str = Field(..., min_length=1, max_length=255)
    gst_number: Optional[str] = None
    email: str
    phone: Optional[str] = None
    website: Optional[str] = None
    address: Optional[str] = None
    license_grade: str


class OrganizationCreate(OrganizationBase):
    """Create organization"""
    subscription_plan: str = "free"


class OrganizationUpdate(BaseModel):
    """Update organization"""
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    address: Optional[str] = None
    annual_turnover: Optional[float] = None
    working_capital: Optional[float] = None


class OrganizationResponse(OrganizationBase):
    """Organization response"""
    id: int
    subscription_plan: str
    is_active: bool
    is_verified: bool
    is_debarred: bool
    created_at: datetime

    class Config:
        from_attributes = True


class OrganizationDetailResponse(OrganizationResponse):
    """Detailed organization response with analytics"""
    annual_turnover: Optional[float] = None
    working_capital: Optional[float] = None
    subscription_start_date: Optional[datetime] = None
    subscription_end_date: Optional[datetime] = None
    vendor_profile: Optional[VendorProfileSchema] = None


class PricingStrategySchema(BaseModel):
    """Pricing strategy schema"""
    strategy_type: str = Field(default="market_based")
    default_markup_percent: float = Field(default=15.00)
    min_margin_percent: float = Field(default=5.00)
    max_margin_percent: float = Field(default=30.00)

    class Config:
        from_attributes = True


class AnalyticsSummarySchema(BaseModel):
    """Daily analytics summary"""
    date: datetime
    tenders_tracked: int = 0
    tenders_eligible: int = 0
    tenders_bid: int = 0
    bids_created: int = 0
    bids_submitted: int = 0
    bids_won: int = 0
    win_rate_percent: float = 0.0
    average_bid_quality_score: float = 0.0
    ai_bids_generated: int = 0
    estimated_ai_cost: float = 0.0

    class Config:
        from_attributes = True


class OrganizationAnalyticsResponse(BaseModel):
    """Organization analytics"""
    organization_id: int
    latest_analytics: Optional[AnalyticsSummarySchema] = None
    analytics_last_7_days: List[AnalyticsSummarySchema] = []
    total_bids_created: int = 0
    total_bids_submitted: int = 0
    total_bids_won: int = 0
    overall_win_rate_percent: float = 0.0
    average_bid_quality: float = 0.0
    total_ai_cost: float = 0.0
