"""
Pydantic schemas for vendor endpoints
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class VendorProfileBase(BaseModel):
    """Base vendor profile schema"""
    max_voltage_level: str = Field(..., description="110kV, 66kV, 33kV, 11kV")
    min_voltage_level: str = Field(default="11kV")
    max_power_capacity_mva: Optional[float] = None
    equipment_experience: Optional[str] = None  # JSON string
    project_references: Optional[str] = None  # JSON string


class VendorProfileCreate(VendorProfileBase):
    """Create vendor profile"""
    total_employees: Optional[int] = None
    technical_staff: Optional[int] = None
    site_engineers: Optional[int] = None


class VendorProfileUpdate(BaseModel):
    """Update vendor profile"""
    max_voltage_level: Optional[str] = None
    min_voltage_level: Optional[str] = None
    max_power_capacity_mva: Optional[float] = None
    equipment_experience: Optional[str] = None
    project_references: Optional[str] = None
    total_employees: Optional[int] = None
    technical_staff: Optional[int] = None
    site_engineers: Optional[int] = None
    iso_certified: Optional[bool] = None
    iso_standards: Optional[str] = None
    previous_projects_count: Optional[int] = None
    client_satisfaction_rating: Optional[float] = None


class VendorProfileResponse(VendorProfileBase):
    """Vendor profile response"""
    id: int
    organization_id: int
    total_employees: Optional[int] = None
    technical_staff: Optional[int] = None
    site_engineers: Optional[int] = None
    iso_certified: bool = False
    iso_standards: Optional[str] = None
    has_in_house_testing: bool = False
    has_field_test_equipment: bool = False
    previous_projects_count: int = 0
    average_project_value: Optional[str] = None
    client_satisfaction_rating: float = 0.0
    created_at: datetime

    class Config:
        from_attributes = True


class VendorCapabilitySchema(BaseModel):
    """Vendor capability summary"""
    voltage_levels: list = []
    power_capacity: Optional[float] = None
    equipment_types: list = []
    certifications: list = []
    past_projects: int = 0
    client_rating: float = 0.0
