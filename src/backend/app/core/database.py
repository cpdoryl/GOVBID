"""
SQLAlchemy Database Configuration
Handles connection pooling, session management, and engine setup
"""

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool
from contextlib import contextmanager
from typing import Generator

from app.core.config import settings


# Create engine with connection pooling
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DATABASE_ECHO,
    pool_size=settings.SQLALCHEMY_POOL_SIZE,
    max_overflow=settings.SQLALCHEMY_MAX_OVERFLOW,
    pool_recycle=settings.SQLALCHEMY_POOL_RECYCLE,
    pool_pre_ping=True,  # Test connections before using
)

# Create sessionmaker
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency for database session
    Usage:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_context() -> Generator[Session, None, None]:
    """
    Context manager for database session (useful in scripts/CLI)
    Usage:
        with get_db_context() as db:
            user = db.query(User).first()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """
    Initialize database
    Creates all tables defined in models
    Called once during app startup
    """
    from app.models.base import Base
    Base.metadata.create_all(bind=engine)


async def close_db() -> None:
    """
    Close database connections
    Called during app shutdown
    """
    engine.dispose()


@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    """
    SQLite-specific pragma for foreign keys
    (For PostgreSQL, this is a no-op)
    """
    pass


# Alembic Setup Instructions:
# 1. Initialize Alembic: alembic init alembic
# 2. Update alembic.ini: sqlalchemy.url = driver://user:password@localhost/dbname
# 3. Update alembic/env.py to import models and set target_metadata
# 4. Create migration: alembic revision --autogenerate -m "message"
# 5. Apply migration: alembic upgrade head
# 6. Downgrade migration: alembic downgrade -1
