"""
Application configuration using Pydantic Settings
Load from .env file in project-config directory
"""

from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # ==================== APP SETTINGS ====================
    APP_NAME: str = "GovBid"
    APP_VERSION: str = "1.0.0"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_ENVIRONMENT: str = "development"
    API_DEBUG: bool = True
    API_ROOT_PATH: str = "/api/v1"

    # ==================== CORS ====================
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8000",
        "https://govbid.local",
    ]

    # ==================== DATABASE ====================
    DATABASE_URL: str = "postgresql://govbid_user:govbid_password@localhost:5432/govbid_db"
    DATABASE_ECHO: bool = False
    SQLALCHEMY_POOL_SIZE: int = 20
    SQLALCHEMY_MAX_OVERFLOW: int = 10
    SQLALCHEMY_POOL_RECYCLE: int = 3600

    # ==================== REDIS ====================
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_TTL_HOURS: int = 24

    # ==================== JWT & SECURITY ====================
    SECRET_KEY: str = "your-super-secret-key-change-in-production-minimum-32-chars-long"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_HOURS: int = 24
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    MFA_ENABLED: bool = False

    # ==================== AI MODELS - APIs ====================
    # Mistral
    MISTRAL_API_KEY: str = "your_mistral_api_key_here"
    MISTRAL_MODEL: str = "mistral-7b-instruct"
    MISTRAL_TIMEOUT_SECONDS: int = 30

    # OpenAI
    OPENAI_API_KEY: str = "your_openai_api_key_here"
    OPENAI_MODEL_SIMPLE: str = "gpt-4o-mini"
    OPENAI_MODEL_COMPLEX: str = "gpt-4o"
    OPENAI_TIMEOUT_SECONDS: int = 30

    # Anthropic Claude
    ANTHROPIC_API_KEY: str = "your_anthropic_api_key_here"
    CLAUDE_MODEL_HAIKU: str = "claude-3-5-haiku-20241022"
    CLAUDE_MODEL_SONNET: str = "claude-3-5-sonnet-20241022"
    ANTHROPIC_TIMEOUT_SECONDS: int = 30

    # ==================== ML MODELS (Local) ====================
    ML_MODELS_PATH: str = "./src/backend/models"
    CATEGORY_CLASSIFIER_PATH: str = "./src/backend/models/category_classifier.pkl"
    WIN_RATE_PREDICTOR_PATH: str = "./src/backend/models/win_rate_predictor.pkl"
    PRICE_OPTIMIZER_PATH: str = "./src/backend/models/price_optimizer.pkl"

    # ==================== EMBEDDINGS ====================
    EMBEDDINGS_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDINGS_DIMENSION: int = 384
    EMBEDDINGS_CACHE_DIR: str = "./embeddings_cache"

    # ==================== AWS ====================
    AWS_REGION: str = "us-east-1"
    AWS_ACCESS_KEY_ID: str = "your_aws_access_key_here"
    AWS_SECRET_ACCESS_KEY: str = "your_aws_secret_key_here"
    AWS_S3_BUCKET_DOCUMENTS: str = "govbid-documents"
    AWS_S3_BUCKET_EMBEDDINGS: str = "govbid-embeddings"

    # ==================== GOVERNMENT PORTALS ====================
    # GeM API
    GEM_SELLER_ID: str = "your_gem_seller_id"
    GEM_API_KEY: str = "your_gem_api_key"
    GEM_PORTAL_URL: str = "https://gem.gov.in/api/v1"

    # UPNISHAD
    UPNISHAD_USERNAME: str = "your_upnishad_username"
    UPNISHAD_PASSWORD: str = "your_upnishad_password"
    UPNISHAD_PORTAL_URL: str = "https://upnishad.gov.in/api/v1"

    # ==================== EMAIL ====================
    EMAIL_PROVIDER: str = "smtp"
    SMTP_SERVER: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = "your_email@gmail.com"
    SMTP_PASSWORD: str = "your_app_password"
    EMAIL_FROM: str = "noreply@govbid.local"
    EMAIL_FROM_NAME: str = "GovBid"

    # ==================== PAYMENT GATEWAY ====================
    RAZORPAY_KEY_ID: str = "your_razorpay_key_id"
    RAZORPAY_KEY_SECRET: str = "your_razorpay_key_secret"
    RAZORPAY_WEBHOOK_SECRET: str = "your_razorpay_webhook_secret"

    # ==================== LOGGING ====================
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"
    LOG_FILE: str = "./logs/govbid.log"

    # ==================== MONITORING ====================
    DATADOG_API_KEY: str = ""
    SENTRY_DSN: str = ""

    # ==================== FEATURE FLAGS ====================
    FEATURE_AI_BID_GENERATION: bool = True
    FEATURE_RAG_PIPELINE: bool = True
    FEATURE_COMPLIANCE_AUTOMATION: bool = True
    FEATURE_REAL_TIME_ALERTS: bool = True

    # ==================== CELERY ====================
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"
    CELERY_TASK_TIMEOUT: int = 3600

    # ==================== FRONTEND ====================
    FRONTEND_URL: str = "http://localhost:3000"
    FRONTEND_BUILD_DIR: str = "../frontend/dist"

    class Config:
        env_file = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            "..",
            "project-config",
            ".env",
        )
        env_file_encoding = "utf-8"
        case_sensitive = True


# Singleton settings instance
settings = Settings()
