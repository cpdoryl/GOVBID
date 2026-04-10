# GovBid Backend - FastAPI Application

AI-powered government procurement SaaS platform backend.

## Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 15
- Redis 7
- Poetry (Python dependency manager)

### Setup

1. **Install dependencies**
```bash
cd src/backend
poetry install
```

2. **Setup environment**
```bash
cp ../../project-config/.env.example .env
# Edit .env with your actual settings
```

3. **Create database tables**
```bash
# Using Alembic migrations
alembic upgrade head

# OR using SQLAlchemy (from Python)
from app.core.database import init_db
init_db()
```

4. **Run development server**
```bash
uvicorn main:app --reload
```

Server will start at `http://localhost:8000`

### API Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

---

## Project Structure

```
src/backend/
├── main.py                  # FastAPI app entry point
├── pyproject.toml           # Poetry dependencies
├── alembic.ini              # Alembic config
├── alembic/                 # Database migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions/            # Migration files
├── app/
│   ├── core/                # Core modules
│   │   ├── config.py        # Settings (pydantic)
│   │   ├── database.py      # SQLAlchemy setup
│   │   ├── security.py      # JWT & password hashing
│   │   └── deps.py          # FastAPI dependencies
│   ├── models/              # SQLAlchemy ORM models
│   │   ├── base.py
│   │   ├── user.py
│   │   ├── organization.py
│   │   ├── vendor_profile.py
│   │   ├── tender.py
│   │   ├── bid.py
│   │   ├── document.py
│   │   └── analytics.py
│   ├── schemas/             # Pydantic request/response schemas
│   │   └── auth.py
│   ├── services/            # Business logic
│   │   └── auth_service.py
│   ├── routers/             # API route handlers
│   │   ├── auth.py          # (to be created)
│   │   ├── organizations.py # (to be created)
│   │   ├── tenders.py       # (to be created)
│   │   ├── bids.py          # (to be created)
│   │   └── ...
│   ├── ai/                  # AI/ML integrations
│   │   ├── tender_parser.py
│   │   ├── bid_generator.py
│   │   └── ...
│   ├── ml/                  # ML models
│   │   ├── category_classifier.py
│   │   └── ...
│   └── models/              # Trained ML model files (.pkl)
└── logs/                    # Application logs
```

---

## Database Schema

### Tables (13 total)

1. **organizations** - Company profiles & subscriptions
2. **users** - User accounts & roles
3. **pricing_strategies** - Organization pricing config
4. **vendor_profiles** - Technical capabilities
5. **tenders** - Government tenders
6. **tender_specifications** - Detailed tender specs
7. **bids** - Generated bids
8. **bid_items** - Line items in bids (BOQ)
9. **bid_approvals** - Bid approval workflow
10. **vendor_documents** - Uploaded documents
11. **tender_embeddings** - RAG vector embeddings
12. **compliance_checks** - Bid compliance validation
13. **analytics_daily** - KPI snapshots
14. **audit_logs** - System activity logs
15. **system_metrics** - Platform-level metrics

### Relationships
- Organization → Users (1:many)
- Organization → Bids (1:many)
- User → Bids (1:many)
- Tender → Bids (1:many)
- Bid → BidItems (1:many)
- Bid → BidApprovals (1:many)

---

## Authentication

### Roles (RBAC)
- **admin** - Full system access
- **bid_manager** - Create & manage bids
- **finance** - Review finances
- **approver** - Approve bids
- **viewer** - Read-only access

### JWT Tokens
- **Access Token**: 24 hours expiration
- **Refresh Token**: 7 days expiration
- Algorithm: HS256
- Header: `Authorization: Bearer <token>`

### Endpoints (STEP 4)
```
POST   /api/v1/auth/register       - Register user + org
POST   /api/v1/auth/login          - Login & get tokens
POST   /api/v1/auth/refresh        - Get new access token
POST   /api/v1/auth/logout         - Logout (clear tokens)
PUT    /api/v1/auth/password       - Change password
```

---

## Configuration

Settings loaded from `.env` file via pydantic-settings:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/db
SQLALCHEMY_ECHO=false

# Redis
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-secret-key (min 32 chars)
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_HOURS=24

# AI APIs
MISTRAL_API_KEY=...
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...

# ML Models
CATEGORY_CLASSIFIER_PATH=./models/category_classifier.pkl
WIN_RATE_PREDICTOR_PATH=./models/win_rate_predictor.pkl
PRICE_OPTIMIZER_PATH=./models/price_optimizer.pkl

# See project-config/.env.example for all settings
```

---

## Development

### Running Tests
```bash
pytest
pytest -v --cov
```

### Code Quality
```bash
# Format code
black .

# Lint
flake8 .
isort .

# Type checking
mypy .
```

### Database Migrations

Create migration after updating models:
```bash
alembic revision --autogenerate -m "Add new field"
alembic upgrade head
```

---

## Deployment

### Docker
```bash
# Build image
docker build -t govbid-backend:latest .

# Run container
docker run -p 8000:8000 \
  -e DATABASE_URL=... \
  -e SECRET_KEY=... \
  govbid-backend:latest
```

### Docker Compose (with PostgreSQL + Redis)
```bash
cd ../../project-config
docker-compose up
```

---

## API Endpoints (Coming in STEP 4-6)

### Auth (STEP 4)
- POST /api/v1/auth/register
- POST /api/v1/auth/login
- POST /api/v1/auth/refresh
- POST /api/v1/auth/logout

### Organizations (STEP 5)
- GET /api/v1/organizations/profile
- PUT /api/v1/organizations/profile
- GET /api/v1/organizations/analytics

### Tenders (STEP 5)
- GET /api/v1/tenders/ (list with filters)
- GET /api/v1/tenders/{id}
- GET /api/v1/tenders/{id}/matches (AI matching)

### Bids (STEP 5-6)
- POST /api/v1/bids/generate (AI-powered)
- GET /api/v1/bids/ (list)
- GET /api/v1/bids/{id}
- PUT /api/v1/bids/{id} (edit)
- POST /api/v1/bids/{id}/submit
- POST /api/v1/bids/{id}/approve

### AI/ML (STEP 6)
- POST /api/v1/tenders/{id}/parse (Mistral)
- POST /api/v1/bids/generate (Multi-model routing)
- POST /api/v1/bids/{id}/score-compliance
- POST /api/v1/bids/{id}/predict-win-rate

---

## Monitoring & Logging

Logs go to `./logs/govbid.log` (configured in settings)

Format: JSON (structured logging)

Log Level: INFO (configurable)

---

## Next Steps

1. **STEP 4**: Create authentication API router (`app/routers/auth.py`)
2. **STEP 5**: Create organization & tender routers
3. **STEP 6**: Create bid router + AI/ML integration
4. **STEP 7**: Frontend setup (React + Vite)
5. **STEP 8**: Testing & optimization

---

## Troubleshooting

### Database connection issues
```
Error: could not connect to server
→ Check DATABASE_URL in .env
→ Ensure PostgreSQL is running
→ Check credentials
```

### Migration errors
```
alembic upgrade head
→ Check alembic/env.py configuration
→ Ensure models.py imports are correct
```

### JWT token errors
```
401 Unauthorized
→ Token may be expired
→ Use refresh endpoint to get new token
→ Check SECRET_KEY matches across requests
```

---

## Contributing

1. Create feature branch
2. Make changes following code style
3. Write tests
4. Create migration if schema changes
5. Submit PR

---

**Version**: 1.0.0  
**Last Updated**: April 9, 2026  
**Owner**: Tech Lead
