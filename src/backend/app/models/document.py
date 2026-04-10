"""
Document Models
Handles vendor documents, compliance, and certifications
"""

from sqlalchemy import Column, String, Integer, DateTime, Boolean, Text, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from app.models.base import BaseModel


class VendorDocument(BaseModel):
    """
    Documents uploaded by vendor
    Certificates, licenses, technical documentation, etc.
    """
    __tablename__ = "vendor_documents"

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)

    # Document Details
    document_type = Column(String(100), nullable=False, index=True)  # Certification, License, Technical, Financial, etc.
    document_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    # File Information
    file_path = Column(String(500), nullable=False)  # S3 or local path
    file_size = Column(Integer, nullable=True)  # In bytes
    file_format = Column(String(20), nullable=True)  # PDF, DOCX, XLS, etc.
    s3_url = Column(String(500), nullable=True)  # Direct S3 URL if stored in AWS

    # Validity
    issue_date = Column(DateTime, nullable=True)
    expiry_date = Column(DateTime, nullable=True)
    is_expired = Column(Boolean, default=False, index=True)
    is_verified = Column(Boolean, default=False)

    # Status
    compliance_status = Column(String(50), default="pending")  # pending, approved, rejected, needs_renewal
    compliance_notes = Column(Text, nullable=True)

    # Relationships
    organization = relationship("Organization", back_populates="documents")

    def __repr__(self) -> str:
        return f"<VendorDocument(org_id={self.organization_id}, type={self.document_type})>"


class TenderEmbedding(BaseModel):
    """
    Vector embeddings for tenders (used in RAG pipeline)
    Stores sentence-transformers embeddings for semantic search
    """
    __tablename__ = "tender_embeddings"

    # Reference
    tender_id = Column(Integer, ForeignKey("tenders.id"), nullable=False, unique=True, index=True)
    tender_reference_number = Column(String(100), nullable=True)

    # Embedding
    # Note: pgvector stores vectors as VECTOR(384) for all-MiniLM-L6-v2 model
    # This is handled by pgvector extension and migrations

    # Metadata
    category = Column(String(100), nullable=True)
    embedding_model = Column(String(100), default="all-MiniLM-L6-v2")
    embedding_dimension = Column(Integer, default=384)

    # Relationships
    tender = relationship("Tender")

    def __repr__(self) -> str:
        return f"<TenderEmbedding(tender_id={self.tender_id})>"


class ComplianceCheck(BaseModel):
    """
    Compliance verification for bids
    Stores whether bids meet tender requirements
    """
    __tablename__ = "compliance_checks"

    bid_id = Column(Integer, ForeignKey("bids.id"), nullable=False, unique=True, index=True)

    # Compliance Items (stored as JSON text for flexibility)
    technical_compliance = Column(String(50), default="pending")  # pass, fail, pending
    commercial_compliance = Column(String(50), default="pending")
    financial_compliance = Column(String(50), default="pending")
    documentation_compliance = Column(String(50), default="pending")

    # Detailed Checks
    technical_details = Column(Text, nullable=True)  # JSON: specific requirements checked
    commercial_details = Column(Text, nullable=True)
    financial_details = Column(Text, nullable=True)
    documentation_details = Column(Text, nullable=True)

    # Overall Score
    overall_compliance_score = Column(Numeric(5, 2), default=0.0)  # 0-100
    compliance_notes = Column(Text, nullable=True)

    # Relationships
    bid = relationship("Bid")

    def __repr__(self) -> str:
        return f"<ComplianceCheck(bid_id={self.bid_id})>"
