"""
Vendors Router
Handles vendor profile and capability management
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user, require_role
from app.models.user import User
from app.models.vendor_profile import VendorProfile
from app.models.organization import Organization
from app.schemas.vendor import (
    VendorProfileResponse,
    VendorProfileCreate,
    VendorProfileUpdate,
    VendorCapabilitySchema,
)

router = APIRouter(prefix="/vendors", tags=["Vendors"])


@router.get("/profile", response_model=VendorProfileResponse)
async def get_vendor_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get current organization's vendor profile
    Contains technical capabilities and experience details
    """
    profile = db.query(VendorProfile).filter(
        VendorProfile.organization_id == current_user.organization_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor profile not found. Create one first.",
        )

    return VendorProfileResponse.model_validate(profile)


@router.post("/profile", response_model=VendorProfileResponse, status_code=201)
async def create_vendor_profile(
    profile_data: VendorProfileCreate,
    current_user: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
):
    """
    Create vendor profile for organization
    Requires admin role
    Only one profile per organization allowed
    """
    # Check if profile already exists
    existing = db.query(VendorProfile).filter(
        VendorProfile.organization_id == current_user.organization_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vendor profile already exists. Use PUT to update.",
        )

    # Create profile
    profile = VendorProfile(
        organization_id=current_user.organization_id,
        **profile_data.model_dump()
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)

    return VendorProfileResponse.model_validate(profile)


@router.put("/profile", response_model=VendorProfileResponse)
async def update_vendor_profile(
    profile_update: VendorProfileUpdate,
    current_user: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
):
    """
    Update vendor profile
    Requires admin role
    """
    profile = db.query(VendorProfile).filter(
        VendorProfile.organization_id == current_user.organization_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor profile not found",
        )

    # Update only provided fields
    update_data = profile_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)

    return VendorProfileResponse.model_validate(profile)


@router.get("/capabilities", response_model=VendorCapabilitySchema)
async def get_vendor_capabilities(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get vendor capabilities summary
    Used for tender matching and bid generation
    """
    profile = db.query(VendorProfile).filter(
        VendorProfile.organization_id == current_user.organization_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor profile not found",
        )

    # Parse equipment experience (JSON string)
    equipment_types = []
    if profile.equipment_experience:
        try:
            import json
            equipment = json.loads(profile.equipment_experience)
            if isinstance(equipment, dict):
                equipment_types = [k for k, v in equipment.items() if v]
            elif isinstance(equipment, list):
                equipment_types = equipment
        except:
            pass

    # Build voltage levels list
    voltage_levels = []
    voltage_map = {"110kV": 4, "66kV": 3, "33kV": 2, "11kV": 1}
    max_level = voltage_map.get(profile.max_voltage_level, 1)
    min_level = voltage_map.get(profile.min_voltage_level, 1)

    for voltage, level in voltage_map.items():
        if min_level <= level <= max_level:
            voltage_levels.append(voltage)

    # Parse certifications
    certifications = []
    if profile.iso_standards:
        certifications = [c.strip() for c in profile.iso_standards.split(",")]

    return VendorCapabilitySchema(
        voltage_levels=voltage_levels,
        power_capacity=profile.max_power_capacity_mva,
        equipment_types=equipment_types,
        certifications=certifications,
        past_projects=profile.previous_projects_count or 0,
        client_rating=profile.client_satisfaction_rating or 0.0,
    )


@router.get("/comparison")
async def compare_capabilities(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get capability comparison metrics
    Shows how organization ranks in market
    """
    profile = db.query(VendorProfile).filter(
        VendorProfile.organization_id == current_user.organization_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vendor profile not found",
        )

    # Get all profiles for comparison
    all_profiles = db.query(VendorProfile).all()

    # Calculate metrics
    avg_employees = sum(p.total_employees or 0 for p in all_profiles) / len(all_profiles) if all_profiles else 0
    avg_projects = sum(p.previous_projects_count or 0 for p in all_profiles) / len(all_profiles) if all_profiles else 0
    avg_rating = sum(p.client_satisfaction_rating or 0 for p in all_profiles) / len(all_profiles) if all_profiles else 0

    # Percentile ranking
    total_vendors = len(all_profiles)
    better_employees = len([p for p in all_profiles if p.total_employees and p.total_employees > (profile.total_employees or 0)])
    better_projects = len([p for p in all_profiles if p.previous_projects_count and p.previous_projects_count > profile.previous_projects_count])
    better_rating = len([p for p in all_profiles if p.client_satisfaction_rating and p.client_satisfaction_rating > profile.client_satisfaction_rating])

    return {
        "organization_id": current_user.organization_id,
        "your_metrics": {
            "employees": profile.total_employees or 0,
            "past_projects": profile.previous_projects_count or 0,
            "client_rating": profile.client_satisfaction_rating or 0.0,
            "max_capacity_mva": profile.max_power_capacity_mva or 0,
        },
        "market_average": {
            "employees": avg_employees,
            "past_projects": avg_projects,
            "client_rating": avg_rating,
        },
        "percentile_ranking": {
            "employees_percentile": round(((total_vendors - better_employees) / total_vendors * 100), 2) if total_vendors > 0 else 0,
            "projects_percentile": round(((total_vendors - better_projects) / total_vendors * 100), 2) if total_vendors > 0 else 0,
            "rating_percentile": round(((total_vendors - better_rating) / total_vendors * 100), 2) if total_vendors > 0 else 0,
        },
    }
