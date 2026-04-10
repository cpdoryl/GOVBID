"""
Bids Router
Handles bid creation, generation, submission, and approval workflow
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc
from datetime import datetime
import uuid

from app.core.database import get_db
from app.core.deps import get_current_user, require_role
from app.models.user import User
from app.models.tender import Tender
from app.models.bid import Bid, BidItem, BidApproval
from app.models.document import ComplianceCheck
from app.schemas.bid import (
    BidCreate,
    BidUpdate,
    BidResponse,
    BidDetailResponse,
    BidGenerateRequest,
    BidGenerateResponse,
    BidSubmitRequest,
    BidSubmitResponse,
    ComplianceScoreSchema,
    BidPredictionSchema,
)

router = APIRouter(prefix="/bids", tags=["Bids"])


@router.get("/", response_model=dict)
async def list_bids(
    status: str = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    List bids for current organization
    Filters by status: draft, ready_for_review, approved, submitted, rejected, withdrawn
    """
    query = db.query(Bid).filter(
        Bid.organization_id == current_user.organization_id
    )

    if status:
        query = query.filter(Bid.status == status)

    total_count = query.count()
    bids = query.order_by(desc(Bid.created_at)).offset(
        (page - 1) * limit
    ).limit(limit).all()

    total_pages = (total_count + limit - 1) // limit

    return {
        "total_count": total_count,
        "page": page,
        "limit": limit,
        "total_pages": total_pages,
        "bids": [BidResponse.model_validate(b) for b in bids],
    }


@router.post("/", response_model=BidDetailResponse, status_code=201)
async def create_bid(
    bid_data: BidCreate,
    current_user: User = Depends(require_role("admin", "bid_manager")),
    db: Session = Depends(get_db),
):
    """
    Create a new bid for a tender
    Requires bid_manager or admin role
    """
    # Verify tender exists
    tender = db.query(Tender).filter(Tender.id == bid_data.tender_id).first()
    if not tender:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tender not found",
        )

    # Create bid with unique reference number
    bid = Bid(
        bid_reference_number=f"BID-{uuid.uuid4().hex[:12].upper()}",
        tender_id=bid_data.tender_id,
        organization_id=current_user.organization_id,
        created_by=current_user.id,
        technical_proposal=bid_data.technical_proposal,
        commercial_proposal=bid_data.commercial_proposal,
        method_statement=bid_data.method_statement,
        quality_assurance_plan=bid_data.quality_assurance_plan,
        total_bid_value=bid_data.total_bid_value,
        final_bid_value=bid_data.final_bid_value,
        discount_percent=bid_data.discount_percent or 0.0,
        delivery_timeline_days=bid_data.delivery_timeline_days,
        warranty_period_months=bid_data.warranty_period_months,
        status="draft",
        is_auto_generated=False,
    )
    db.add(bid)
    db.flush()

    # Add bid items if provided
    if bid_data.items:
        for item_data in bid_data.items:
            # Calculate totals
            total_value = item_data.quantity * item_data.unit_rate
            gst_amount = total_value * (item_data.gst_rate / 100)
            total_with_gst = total_value + gst_amount

            item = BidItem(
                bid_id=bid.id,
                item_description=item_data.item_description,
                item_code=item_data.item_code,
                hsn_code=item_data.hsn_code,
                quantity=item_data.quantity,
                unit=item_data.unit,
                unit_rate=item_data.unit_rate,
                total_value=total_value,
                gst_rate=item_data.gst_rate,
                gst_amount=gst_amount,
                total_with_gst=total_with_gst,
                make_model=item_data.make_model,
                delivery_days=item_data.delivery_days,
            )
            db.add(item)

    db.commit()
    db.refresh(bid)

    return BidDetailResponse.model_validate(bid)


@router.get("/{bid_id}", response_model=BidDetailResponse)
async def get_bid_detail(
    bid_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get detailed bid information
    User can only view bids from their organization
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    return BidDetailResponse.model_validate(bid)


@router.put("/{bid_id}", response_model=BidDetailResponse)
async def update_bid(
    bid_id: int,
    bid_update: BidUpdate,
    current_user: User = Depends(require_role("admin", "bid_manager")),
    db: Session = Depends(get_db),
):
    """
    Update bid (only if status is draft)
    Requires bid_manager or admin role
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    if bid.status != "draft":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Can only update bids in draft status",
        )

    # Update fields
    update_data = bid_update.model_dump(exclude_unset=True, exclude={"items"})
    for field, value in update_data.items():
        setattr(bid, field, value)

    # Update items if provided
    if bid_update.items is not None:
        # Delete existing items
        db.query(BidItem).filter(BidItem.bid_id == bid.id).delete()

        # Add new items
        for item_data in bid_update.items:
            total_value = item_data.quantity * item_data.unit_rate
            gst_amount = total_value * (item_data.gst_rate / 100)
            total_with_gst = total_value + gst_amount

            item = BidItem(
                bid_id=bid.id,
                item_description=item_data.item_description,
                item_code=item_data.item_code,
                hsn_code=item_data.hsn_code,
                quantity=item_data.quantity,
                unit=item_data.unit,
                unit_rate=item_data.unit_rate,
                total_value=total_value,
                gst_rate=item_data.gst_rate,
                gst_amount=gst_amount,
                total_with_gst=total_with_gst,
                make_model=item_data.make_model,
                delivery_days=item_data.delivery_days,
            )
            db.add(item)

    db.commit()
    db.refresh(bid)

    return BidDetailResponse.model_validate(bid)


@router.post("/{bid_id}/generate-with-ai", response_model=BidGenerateResponse)
async def generate_bid_with_ai(
    bid_id: int,
    generate_request: BidGenerateRequest,
    current_user: User = Depends(require_role("admin", "bid_manager")),
    db: Session = Depends(get_db),
):
    """
    Generate bid content using AI
    Uses multi-model routing strategy based on complexity

    Models:
    - mistral-7b: Fast, cost-effective for simple bids
    - gpt-4o-mini: Good quality, medium cost
    - claude-haiku: Fast, cheap alternative
    - claude-sonnet: Best quality for complex bids
    - auto: Intelligent routing based on tender complexity
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    # Get tender details
    tender = db.query(Tender).filter(Tender.id == bid.tender_id).first()

    # For now, return mock response
    # In STEP 7, we'll integrate actual AI APIs
    import time
    start_time = time.time()

    return BidGenerateResponse(
        success=True,
        bid_id=bid.id,
        bid_reference_number=bid.bid_reference_number,
        ai_model_used=generate_request.ai_model,
        tokens_used=1500,
        estimated_cost=2.50,  # INR
        generation_time_seconds=time.time() - start_time,
        quality_score=85.0,
        message="Bid generation would use selected AI model (mocked in this phase)",
    )


@router.post("/{bid_id}/review", response_model=dict)
async def submit_for_review(
    bid_id: int,
    current_user: User = Depends(require_role("admin", "bid_manager")),
    db: Session = Depends(get_db),
):
    """
    Submit bid for review and approval
    Changes status from draft to ready_for_review
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    if bid.status != "draft":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only draft bids can be submitted for review",
        )

    bid.status = "ready_for_review"
    db.commit()

    return {
        "success": True,
        "bid_id": bid.id,
        "new_status": "ready_for_review",
        "message": "Bid submitted for review",
    }


@router.post("/{bid_id}/approve", response_model=dict)
async def approve_bid(
    bid_id: int,
    approval_comments: str = Query(None),
    current_user: User = Depends(require_role("admin", "approver")),
    db: Session = Depends(get_db),
):
    """
    Approve bid for submission
    Requires approver or admin role
    """
    bid = db.query(Bid).filter(Bid.id == bid_id).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    if bid.status != "ready_for_review":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only bids ready for review can be approved",
        )

    # Create approval record
    approval = BidApproval(
        bid_id=bid.id,
        approver_id=current_user.id,
        approval_level="final",
        approval_status="approved",
        approval_comments=approval_comments,
        approved_at=datetime.utcnow(),
    )
    db.add(approval)

    bid.status = "approved"
    db.commit()

    return {
        "success": True,
        "bid_id": bid.id,
        "new_status": "approved",
        "approved_by": current_user.full_name,
        "message": "Bid approved successfully",
    }


@router.post("/{bid_id}/submit", response_model=BidSubmitResponse)
async def submit_bid_to_portal(
    bid_id: int,
    submit_request: BidSubmitRequest,
    current_user: User = Depends(require_role("admin", "bid_manager")),
    db: Session = Depends(get_db),
):
    """
    Submit approved bid to government tender portal
    Integration with portal APIs (GeM, KPTCL, UPNISHAD)
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    if bid.status != "approved":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only approved bids can be submitted",
        )

    # In production, submit to actual portal
    # For now, mock the submission
    bid.status = "submitted"
    bid.submission_date = datetime.utcnow()
    bid.submission_status = "confirmed"
    db.commit()

    return BidSubmitResponse(
        success=True,
        bid_reference_number=bid.bid_reference_number,
        submission_status="confirmed",
        submission_timestamp=bid.submission_date,
        portal_reference=f"PORTAL-{uuid.uuid4().hex[:10].upper()}",
    )


@router.get("/{bid_id}/compliance", response_model=ComplianceScoreSchema)
async def check_bid_compliance(
    bid_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Check bid compliance against tender requirements
    Evaluates technical, commercial, financial, and documentation compliance
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    # Mock compliance check
    # In production, would evaluate against tender requirements
    return ComplianceScoreSchema(
        technical_compliance="pass",
        commercial_compliance="pass",
        financial_compliance="pass",
        documentation_compliance="pass",
        overall_compliance_score=95.0,
        compliance_notes="Bid meets all tender requirements",
        issues_found=[],
    )


@router.get("/{bid_id}/predictions", response_model=BidPredictionSchema)
async def get_bid_predictions(
    bid_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get ML model predictions for bid
    Includes win probability, price competitiveness, and category match
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    # Mock ML predictions
    # In production, would use trained ML models
    return BidPredictionSchema(
        bid_id=bid.id,
        win_probability=0.72,  # 72% chance
        price_competitiveness=78.5,  # 78.5/100
        category_match_score=90.0,  # 90/100
        confidence_level="high",
    )


@router.delete("/{bid_id}")
async def delete_bid(
    bid_id: int,
    current_user: User = Depends(require_role("admin", "bid_manager")),
    db: Session = Depends(get_db),
):
    """
    Delete bid (only draft status)
    """
    bid = db.query(Bid).filter(
        and_(
            Bid.id == bid_id,
            Bid.organization_id == current_user.organization_id,
        )
    ).first()

    if not bid:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bid not found",
        )

    if bid.status != "draft":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Can only delete draft bids",
        )

    db.delete(bid)
    db.commit()

    return {
        "success": True,
        "message": "Bid deleted successfully",
    }
