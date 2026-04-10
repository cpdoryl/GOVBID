"""
SQLAlchemy Base Model
All database models inherit from this base
Provides common columns: id, created_at, updated_at
"""

from sqlalchemy import Column, Integer, DateTime, func
from sqlalchemy.orm import declarative_base
from datetime import datetime


Base = declarative_base()


class BaseModel(Base):
    """
    Abstract base model with common fields
    All models should inherit from this
    """
    __abstract__ = True

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(
        DateTime,
        server_default=func.now(),
        default=datetime.utcnow,
    )
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        default=datetime.utcnow,
    )

    def __repr__(self) -> str:
        """String representation of model instance"""
        return f"<{self.__class__.__name__}(id={self.id})>"
