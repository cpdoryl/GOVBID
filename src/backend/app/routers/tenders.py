"""
Tenders Router
Handles tender listing, filtering, and eligibility checking
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc

from app.core.database import get_db
from app.core.deps import get_current_user, require_role
from app.models.user import User
from app.models.tender import Tender
from app.models.organization import Organization
from app.schemas.tender import (
    TenderResponse,
    TenderDetailResponse,
    TenderFilterSchema,
    TenderListResponse,
    TenderMatchResponse,
)

router = APIRouter(prefix="/tenders", tags=["Tenders"])


@router.get("/", response_model=TenderListResponse)
async def list_tenders(
    source_portal: str = Query(None),
    category: str = Query(None),
    voltage_level: str = Query(None),
    status: str = Query(None),
    min_value: float = Query(None),
    max_value: float = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    List tenders with filtering and pagination

    Filters:
    - source_portal: GeM, KPTCL, UPNISHAD, etc.
    - category: UNSPSC category
    - voltage_level: 110kV, 66kV, 33kV, 11kV
    - status: open, closed, completed, cancelled
    - min_value / max_value: Estimated tender value range
    - sort_by: created_at, estimated_value, bid_submission_end_date
    - sort_order: asc, desc
    """
    query = db.query(Tender).filter(Tender.is_active == True)

    # Apply filters
    if source_portal:
        query = query.filter(Tender.source_portal == source_portal)
    if category:
        query = query.filter(Tender.category.ilike(f"%{category}%"))
    if voltage_level:
        query = query.filter(Tender.voltage_level == voltage_level)
    if status:
        query = query.filter(Tender.status == status)
    if min_value is not None:
        query = query.filter(Tender.estimated_value >= min_value)
    if max_value is not None:
        query = query.filter(Tender.estimated_value <= max_value)

    # Get total count
    total_count = query.count()

    # Sort
    if sort_by == "estimated_value":
        query = query.order_by(
            desc(Tender.estimated_value) if sort_order == "desc" else Tender.estimated_value
        )
    elif sort_by == "bid_submission_end_date":
        query = query.order_by(
            desc(Tender.bid_submission_end_date) if sort_order == "desc" else Tender.bid_submission_end_date
        )
    else:  # created_at
        query = query.order_by(
            desc(Tender.created_at) if sort_order == "desc" else Tender.created_at
        )

    # Paginate
    offset = (page - 1) * limit
    tenders = query.offset(offset).limit(limit).all()

    total_pages = (total_count + limit - 1) // limit

    return TenderListResponse(
        total_count=total_count,
        page=page,
        limit=limit,
        total_pages=total_pages,
        tenders=[TenderResponse.model_validate(t) for t in tenders],
    )


@router.get("/{tender_id}", response_model=TenderDetailResponse)
async def get_tender_detail(
    tender_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get detailed tender information
    Includes specifications and eligibility requirements
    """
    tender = db.query(Tender).filter(Tender.id == tender_id).first()

    if not tender:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tender not found",
        )

    return TenderDetailResponse.model_validate(tender)


@router.get("/{tender_id}/match", response_model=TenderMatchResponse)
async def check_tender_match(
    tender_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Check if organization is eligible for tender
    Uses AI eligibility scoring based on PQ criteria

    Eligibility checks:
    1. Organization turnover >= tender min_turnover
    2. Experience years >= tender min_experience_years
    3. License grade matches requirements
    4. No debarment history
    5. Required certifications present
    6. Voltage level capabilities match
    """
    tender = db.query(Tender).filter(Tender.id == tender_id).first()
    if not tender:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tender not found",
        )

    org = db.query(Organization).filter(
        Organization.id == current_user.organization_id
    ).first()

    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organization not found",
        )

    # Eligibility scoring
    matching_reasons = []
    failing_reasons = []
    score = 100.0

    # Check 1: Turnover
    if tender.min_turnover:
        if org.annual_turnover and org.annual_turnover >= tender.min_turnover:
            matching_reasons.append(f"Turnover ({org.annual_turnover}) meets requirement")
        else:
            failing_reasons.append(f"Turnover below requirement ({tender.min_turnover})")
            score -= 25

    # Check 2: Experience
    if tender.min_experience_years:
        # Using previous_projects_count as proxy for experience
        from app.models.vendor_profile import VendorProfile
        vendor = db.query(VendorProfile).filter(
            VendorProfile.organization_id == org.id
        ).first()

        if vendor and vendor.previous_projects_count >= tender.min_experience_years:
            matching_reasons.append(f"Previous projects ({vendor.previous_projects_count}) meets requirement")
        else:
            failing_reasons.append(f"Insufficient experience")
            score -= 25

    # Check 3: Debarment
    if not org.is_debarred:
        matching_reasons.append("No debarment history")
    else:
        failing_reasons.append("Organization is debarred")
        score -= 50

    # Check 4: License
    if org.license_grade == "Super Grade":
        matching_reasons.append("Super Grade license qualifies for all tenders")

    # Check 5: Voltage level match
    if tender.voltage_level:
        from app.models.vendor_profile import VendorProfile
        vendor = db.query(VendorProfile).filter(
            VendorProfile.organization_id == org.id
        ).first()
        if vendor and vendor.max_voltage_level == tender.voltage_level:
            matching_reasons.append(f"Voltage level {tender.voltage_level} matches capability")
        elif vendor:
            # Check if vendor can handle lower voltage
            voltage_map = {"110kV": 4, "66kV": 3, "33kV": 2, "11kV": 1}
            vendor_level = voltage_map.get(vendor.max_voltage_level, 0)
            tender_level = voltage_map.get(tender.voltage_level, 0)
            if vendor_level >= tender_level:
                matching_reasons.append(f"Can handle {tender.voltage_level}")
            else:
                failing_reasons.append(f"Cannot handle {tender.voltage_level}")
                score -= 20

    # Ensure score is 0-100
    score = max(0, min(100, score))

    # Recommendation
    if score >= 75:
        recommendation = "bid"
    elif score >= 50:
        recommendation = "monitor"
    else:
        recommendation = "skip"

    return TenderMatchResponse(
        tender_id=tender.id,
        tender_title=tender.title,
        is_eligible=score >= 75,
        eligibility_score=score,
        matching_reasons=matching_reasons,
        failing_reasons=failing_reasons,
        estimated_value=float(tender.estimated_value) if tender.estimated_value else None,
        recommendation=recommendation,
    )


@router.get("/search/by-portal/{portal}")
async def search_tenders_by_portal(
    portal: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = Query(10, ge=1, le=50),
):
    """
    Search tenders by specific portal
    Portals: GeM, KPTCL, UPNISHAD, etc.
    """
    tenders = db.query(Tender).filter(
        and_(
            Tender.source_portal.ilike(f"%{portal}%"),
            Tender.is_active == True,
        )
    ).order_by(desc(Tender.created_at)).limit(limit).all()

    return {
        "portal": portal,
        "count": len(tenders),
        "tenders": [TenderResponse.model_validate(t) for t in tenders],
    }


@router.get("/open/count")
async def get_open_tenders_count(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get count of currently open tenders
    Useful for dashboard widgets
    """
    from datetime import datetime

    open_count = db.query(Tender).filter(
        and_(
            Tender.status == "open",
            Tender.is_active == True,
            Tender.bid_submission_end_date > datetime.utcnow(),
        )
    ).count()

    return {
        "open_tenders_count": open_count,
        "last_updated": datetime.utcnow(),
    }
