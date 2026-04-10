"""
Pydantic schemas for tender endpoints
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class TenderSpecificationSchema(BaseModel):
    """Tender specification item"""
    spec_type: str
    spec_key: str
    spec_value: str
    unit: Optional[str] = None
    quantity: Optional[str] = None

    class Config:
        from_attributes = True


class TenderBase(BaseModel):
    """Base tender schema"""
    tender_id: str = Field(..., description="Unique tender ID from portal")
    title: str
    category: str
    source_portal: str = Field(..., description="GeM, KPTCL, UPNISHAD, etc.")
    voltage_level: Optional[str] = None
    estimated_value: Optional[float] = None


class TenderCreate(TenderBase):
    """Create tender (admin only)"""
    description: Optional[str] = None
    technical_specs: Optional[str] = None
    bid_submission_end_date: datetime


class TenderResponse(TenderBase):
    """Tender response"""
    id: int
    status: str
    is_active: bool
    bid_submission_end_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class TenderDetailResponse(TenderResponse):
    """Detailed tender response"""
    description: Optional[str] = None
    equipment_type: Optional[str] = None
    power_rating: Optional[str] = None
    quantity: Optional[int] = None
    min_turnover: Optional[float] = None
    min_experience_years: Optional[int] = None
    required_certifications: Optional[str] = None
    issue_date: Optional[datetime] = None
    bid_submission_start_date: Optional[datetime] = None
    bid_opening_date: Optional[datetime] = None
    tender_completion_date: Optional[datetime] = None
    contact_person: Optional[str] = None
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    specifications: List[TenderSpecificationSchema] = []
    is_bidding_open: bool = False


class TenderFilterSchema(BaseModel):
    """Tender filter parameters"""
    source_portal: Optional[str] = None
    category: Optional[str] = None
    voltage_level: Optional[str] = None
    status: Optional[str] = None
    min_estimated_value: Optional[float] = None
    max_estimated_value: Optional[float] = None
    sort_by: str = Field(default="created_at", description="created_at, estimated_value, bid_submission_end_date")
    sort_order: str = Field(default="desc", description="asc or desc")
    page: int = Field(default=1, ge=1)
    limit: int = Field(default=20, ge=1, le=100)


class TenderListResponse(BaseModel):
    """Paginated tender list response"""
    total_count: int
    page: int
    limit: int
    total_pages: int
    tenders: List[TenderResponse]


class TenderMatchResponse(BaseModel):
    """Tender match result (AI eligibility check)"""
    tender_id: int
    tender_title: str
    is_eligible: bool
    eligibility_score: float = Field(..., ge=0, le=100, description="0-100%")
    matching_reasons: List[str]
    failing_reasons: List[str]
    estimated_value: Optional[float] = None
    recommendation: str = Field(..., description="bid, monitor, skip")
