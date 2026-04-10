"""
GovBid Backend - FastAPI Application Entry Point
Run with: uvicorn main:app --reload
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.database import init_db, close_db
from app.routers import auth, organizations, vendors, tenders, bids


# Configure logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage app startup and shutdown
    Startup: Initialize database
    Shutdown: Close database connections
    """
    logger.info("Starting GovBid API")

    # Startup
    init_db()
    logger.info("Database initialized")

    yield

    # Shutdown
    await close_db()
    logger.info("Database connections closed")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description="AI-Powered Government Procurement SaaS Platform",
    version=settings.APP_VERSION,
    debug=settings.API_DEBUG,
    lifespan=lifespan,
)


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== HEALTH CHECK ====================
@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint
    Returns 200 OK if API is running
    """
    return {
        "status": "ok",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.API_ENVIRONMENT,
    }


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API info"""
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "openapi_schema": "/openapi.json",
    }


# ==================== ERROR HANDLERS ====================
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Handle uncaught exceptions"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)

    if settings.API_DEBUG:
        raise exc

    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


# ==================== ROUTE REGISTRATION ====================
# Include routers under /api/v1 prefix
app.include_router(auth.router, prefix="/api/v1")
app.include_router(organizations.router, prefix="/api/v1")
app.include_router(vendors.router, prefix="/api/v1")
app.include_router(tenders.router, prefix="/api/v1")
app.include_router(bids.router, prefix="/api/v1")
# More routers coming in next steps:
# - ai (tender parsing, bid generation)


# ==================== RUN APPLICATION ====================
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.API_DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
