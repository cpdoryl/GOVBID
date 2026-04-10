"""
Pydantic schemas for bid endpoints
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


class BidItemSchema(BaseModel):
    """Bid line item (BOQ)"""
    item_description: str
    item_code: Optional[str] = None
    hsn_code: Optional[str] = None
    quantity: float
    unit: str
    unit_rate: float
    gst_rate: float = 0.0
    make_model: Optional[str] = None
    delivery_days: Optional[int] = None

    class Config:
        from_attributes = True


class BidBase(BaseModel):
    """Base bid schema"""
    tender_id: int
    total_bid_value: float
    final_bid_value: float
    discount_percent: Optional[float] = 0.0


class BidCreate(BidBase):
    """Create bid"""
    technical_proposal: str
    commercial_proposal: str
    method_statement: Optional[str] = None
    quality_assurance_plan: Optional[str] = None
    delivery_timeline_days: Optional[int] = None
    warranty_period_months: Optional[int] = None
    items: Optional[List[BidItemSchema]] = []


class BidUpdate(BaseModel):
    """Update bid (draft only)"""
    technical_proposal: Optional[str] = None
    commercial_proposal: Optional[str] = None
    method_statement: Optional[str] = None
    quality_assurance_plan: Optional[str] = None
    total_bid_value: Optional[float] = None
    final_bid_value: Optional[float] = None
    discount_percent: Optional[float] = None
    delivery_timeline_days: Optional[int] = None
    warranty_period_months: Optional[int] = None
    items: Optional[List[BidItemSchema]] = None


class BidResponse(BidBase):
    """Bid response"""
    id: int
    bid_reference_number: str
    status: str
    is_auto_generated: bool
    generation_model_used: Optional[str] = None
    compliance_score: Optional[float] = None
    ai_quality_score: Optional[float] = None
    estimated_win_probability: Optional[float] = None
    price_competitiveness_score: Optional[float] = None
    created_at: datetime
    submission_date: Optional[datetime] = None

    class Config:
        from_attributes = True


class BidDetailResponse(BidResponse):
    """Detailed bid response"""
    technical_proposal: str
    commercial_proposal: str
    method_statement: Optional[str] = None
    quality_assurance_plan: Optional[str] = None
    manual_quality_review: Optional[str] = None
    items: List[BidItemSchema] = []
    submission_status: Optional[str] = None
    submission_error: Optional[str] = None


class BidGenerateRequest(BaseModel):
    """Request to generate bid using AI"""
    tender_id: int
    ai_model: str = Field(default="auto", description="auto, mistral, gpt-4o-mini, claude-haiku, claude-sonnet")
    include_method_statement: bool = True
    include_qa_plan: bool = True
    custom_prompt: Optional[str] = None


class BidGenerateResponse(BaseModel):
    """Response from bid generation"""
    success: bool
    bid_id: Optional[int] = None
    bid_reference_number: Optional[str] = None
    ai_model_used: str
    tokens_used: int
    estimated_cost: float  # INR
    generation_time_seconds: float
    quality_score: float
    message: str


class BidApprovalSchema(BaseModel):
    """Bid approval workflow"""
    bid_id: int
    approval_level: str = Field(..., description="finance, technical, final")
    approval_status: str = Field(..., description="pending, approved, rejected")
    approval_comments: Optional[str] = None

    class Config:
        from_attributes = True


class BidSubmitRequest(BaseModel):
    """Submit bid to tender portal"""
    bid_id: int
    final_check_passed: bool = True
    submission_notes: Optional[str] = None


class BidSubmitResponse(BaseModel):
    """Response from bid submission"""
    success: bool
    bid_reference_number: str
    submission_status: str  # confirmed, pending, failed
    submission_timestamp: datetime
    error_message: Optional[str] = None
    portal_reference: Optional[str] = None


class ComplianceScoreSchema(BaseModel):
    """Compliance evaluation for bid"""
    technical_compliance: str = Field(..., description="pass, fail, pending")
    commercial_compliance: str
    financial_compliance: str
    documentation_compliance: str
    overall_compliance_score: float = Field(..., ge=0, le=100)
    compliance_notes: Optional[str] = None
    issues_found: List[str] = []


class BidPredictionSchema(BaseModel):
    """ML predictions for bid"""
    bid_id: int
    win_probability: float = Field(..., ge=0, le=1, description="0-1 (0-100%)")
    price_competitiveness: float = Field(..., ge=0, le=100, description="0-100%")
    category_match_score: float = Field(..., ge=0, le=100)
    predicted_winner_price_range: Optional[dict] = None
    confidence_level: str = Field(..., description="high, medium, low")
