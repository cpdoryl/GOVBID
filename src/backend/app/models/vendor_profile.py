"""
Vendor Profile Model
Stores technical capabilities, experience, and qualifications
"""

from sqlalchemy import Column, String, Integer, Float, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.models.base import BaseModel


class VendorProfile(BaseModel):
    """
    Vendor profile with technical capabilities
    Links to Organization, stores equipment experience
    """
    __tablename__ = "vendor_profiles"

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, unique=True, index=True)

    # Technical Capabilities
    max_voltage_level = Column(String(20), default="33kV", nullable=False)  # 110kV, 66kV, 33kV, 11kV
    min_voltage_level = Column(String(20), default="11kV", nullable=False)
    max_power_capacity_mva = Column(Float, nullable=True)  # Maximum capacity they can handle

    # Key Experience Areas (JSON string format - can be stored as TEXT)
    equipment_experience = Column(Text, nullable=True)  # JSON: {"transformers": true, "breakers": true, ...}
    project_references = Column(Text, nullable=True)  # JSON: list of past projects

    # Team & Workforce
    total_employees = Column(Integer, nullable=True)
    technical_staff = Column(Integer, nullable=True)
    site_engineers = Column(Integer, nullable=True)

    # Quality & Certifications
    iso_certified = Column(Boolean, default=False)
    iso_standards = Column(String(500), nullable=True)  # e.g., "ISO 9001:2015, ISO 45001:2018"
    has_in_house_testing = Column(Boolean, default=False)
    has_field_test_equipment = Column(Boolean, default=False)

    # Past Performance
    previous_projects_count = Column(Integer, default=0)
    average_project_value = Column(String(50), nullable=True)  # As string for flexibility
    client_satisfaction_rating = Column(Float, default=0.0)  # 0-5 stars

    # Relationships
    organization = relationship("Organization", back_populates="vendor_profile")

    def __repr__(self) -> str:
        return f"<VendorProfile(org_id={self.organization_id}, max_voltage={self.max_voltage_level})>"
