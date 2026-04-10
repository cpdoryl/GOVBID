"""
Organizations Router
Handles organization profile, settings, and analytics
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from datetime import datetime, timedelta

from app.core.database import get_db
from app.core.deps import get_current_user, require_role
from app.models.user import User
from app.models.organization import Organization, PricingStrategy
from app.models.analytics import AnalyticsDaily
from app.schemas.organization import (
    OrganizationResponse,
    OrganizationDetailResponse,
    OrganizationUpdate,
    PricingStrategySchema,
    AnalyticsSummarySchema,
    OrganizationAnalyticsResponse,
)

router = APIRouter(prefix="/organizations", tags=["Organizations"])


@router.get("/profile", response_model=OrganizationDetailResponse)
async def get_organization_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get current user's organization profile
    Includes vendor capabilities and subscription info
    """
    org = db.query(Organization).filter(
        Organization.id == current_user.organization_id
    ).first()

    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organization not found",
        )

    return OrganizationDetailResponse.model_validate(org)


@router.put("/profile", response_model=OrganizationDetailResponse)
async def update_organization_profile(
    org_update: OrganizationUpdate,
    current_user: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
):
    """
    Update organization profile
    Requires admin role
    """
    org = db.query(Organization).filter(
        Organization.id == current_user.organization_id
    ).first()

    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organization not found",
        )

    # Update only provided fields
    update_data = org_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(org, field, value)

    db.commit()
    db.refresh(org)

    return OrganizationDetailResponse.model_validate(org)


@router.get("/pricing-strategy", response_model=PricingStrategySchema)
async def get_pricing_strategy(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get organization's pricing strategy
    Used for bid pricing calculations
    """
    strategy = db.query(PricingStrategy).filter(
        PricingStrategy.organization_id == current_user.organization_id
    ).first()

    if not strategy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pricing strategy not found",
        )

    return PricingStrategySchema.model_validate(strategy)


@router.put("/pricing-strategy", response_model=PricingStrategySchema)
async def update_pricing_strategy(
    strategy_update: PricingStrategySchema,
    current_user: User = Depends(require_role("admin", "finance")),
    db: Session = Depends(get_db),
):
    """
    Update organization's pricing strategy
    Requires admin or finance role

    Strategy types:
    - market_based: Use market research for pricing
    - cost_plus: Add markup to cost
    - competitive: Match competitor pricing
    - custom: Custom formula
    """
    strategy = db.query(PricingStrategy).filter(
        PricingStrategy.organization_id == current_user.organization_id
    ).first()

    if not strategy:
        # Create if doesn't exist
        strategy = PricingStrategy(
            organization_id=current_user.organization_id,
            **strategy_update.model_dump()
        )
        db.add(strategy)
    else:
        # Update existing
        update_data = strategy_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(strategy, field, value)

    db.commit()
    db.refresh(strategy)

    return PricingStrategySchema.model_validate(strategy)


@router.get("/analytics", response_model=OrganizationAnalyticsResponse)
async def get_organization_analytics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get organization analytics and KPIs
    Includes latest daily snapshot and 7-day history
    """
    org_id = current_user.organization_id

    # Get latest analytics
    latest = db.query(AnalyticsDaily).filter(
        AnalyticsDaily.organization_id == org_id
    ).order_by(desc(AnalyticsDaily.date)).first()

    # Get last 7 days analytics
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    last_7_days = db.query(AnalyticsDaily).filter(
        AnalyticsDaily.organization_id == org_id,
        AnalyticsDaily.date >= seven_days_ago,
    ).order_by(desc(AnalyticsDaily.date)).all()

    # Calculate totals from last 7 days
    total_bids_created = sum(a.bids_created for a in last_7_days)
    total_bids_submitted = sum(a.bids_submitted for a in last_7_days)
    total_bids_won = sum(a.bids_won for a in last_7_days)
    total_ai_cost = sum(float(a.estimated_ai_cost or 0) for a in last_7_days)

    # Calculate win rate
    overall_win_rate = 0.0
    if total_bids_submitted > 0:
        overall_win_rate = (total_bids_won / total_bids_submitted) * 100

    # Calculate average quality
    average_bid_quality = 0.0
    if last_7_days:
        avg_scores = [a.average_bid_quality_score for a in last_7_days if a.average_bid_quality_score]
        if avg_scores:
            average_bid_quality = sum(avg_scores) / len(avg_scores)

    return OrganizationAnalyticsResponse(
        organization_id=org_id,
        latest_analytics=AnalyticsSummarySchema.model_validate(latest) if latest else None,
        analytics_last_7_days=[
            AnalyticsSummarySchema.model_validate(a) for a in last_7_days
        ],
        total_bids_created=total_bids_created,
        total_bids_submitted=total_bids_submitted,
        total_bids_won=total_bids_won,
        overall_win_rate_percent=overall_win_rate,
        average_bid_quality=average_bid_quality,
        total_ai_cost=total_ai_cost,
    )


@router.get("/subscription-status", response_model=dict)
async def get_subscription_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get organization's subscription status
    Shows current plan, expiry date, features available
    """
    org = db.query(Organization).filter(
        Organization.id == current_user.organization_id
    ).first()

    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organization not found",
        )

    return {
        "subscription_plan": org.subscription_plan,
        "subscription_start_date": org.subscription_start_date,
        "subscription_end_date": org.subscription_end_date,
        "is_active": org.is_subscription_active,
        "days_remaining": (
            (org.subscription_end_date - datetime.utcnow()).days
            if org.subscription_end_date else None
        ),
    }
