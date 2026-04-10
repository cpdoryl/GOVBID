# GovBid Developer Quick Start Guide

**For**: Developers starting work on Session 2  
**Duration**: 5 minutes to understand the project  
**Updated**: April 9, 2026 (Session 1 Complete)

---

## 🎯 What We Built (Session 1)

**Complete FastAPI Backend**: 36+ REST APIs ready to use  
**Database**: 15 tables, all relationships configured  
**Authentication**: JWT-based with 5 roles  
**Multi-model AI**: Framework for 5 AI models ready  

---

## ⚡ 30-Second Setup

```bash
# 1. Start services (from project root)
cd project-config
docker-compose up

# 2. Initialize database (in another terminal)
cd src/backend
poetry install
alembic upgrade head

# 3. Run backend (in another terminal)
poetry run uvicorn main:app --reload

# 4. Visit
http://localhost:8000/docs
```

**Done!** You now have:
- PostgreSQL running on port 5432
- Redis running on port 6379
- Backend running on port 8000
- pgAdmin on port 5050
- Swagger UI showing all 36+ endpoints

---

## 📚 Key Files to Know

### Core Backend
```
main.py                     Entry point, routes registration
app/core/config.py         All settings from .env
app/core/database.py       Database connection & sessions
app/core/security.py       JWT tokens, password hashing
app/core/deps.py           Auth dependencies, RBAC
```

### Database Models
```
app/models/user.py         User accounts, roles
app/models/organization.py Organization, pricing
app/models/vendor_profile.pyVendor capabilities
app/models/tender.py       Tenders, specifications
app/models/bid.py          Bids, items, approvals
```

### API Routes
```
app/routers/auth.py        Login, register, tokens (7 endpoints)
app/routers/organizations.pyOrg profile, analytics (5 endpoints)
app/routers/vendors.py     Vendor profiles (5 endpoints)
app/routers/tenders.py     Tender search, match (6 endpoints)
app/routers/bids.py        Bid management (12 endpoints)
```

### Schemas (Request/Response)
```
app/schemas/auth.py
app/schemas/organization.py
app/schemas/vendor.py
app/schemas/tender.py
app/schemas/bid.py
```

### Documentation
```
API_ENDPOINTS.md           Full endpoint reference (36+)
SETUP_INSTRUCTIONS.md      Detailed setup guide
BUILD_SUMMARY_SESSION_1.md Complete build overview
README.md                  Project overview
```

---

## 🔑 Common Tasks

### Add a New Endpoint

1. **Create Pydantic schema** in `app/schemas/myrouter.py`:
```python
from pydantic import BaseModel

class MyRequestSchema(BaseModel):
    field1: str
    field2: int
```

2. **Add route** in `app/routers/myrouter.py`:
```python
from fastapi import APIRouter, Depends
from app.core.deps import get_current_user

router = APIRouter(prefix="/myrouter", tags=["MyRouter"])

@router.get("/endpoint")
async def my_endpoint(current_user = Depends(get_current_user)):
    return {"message": "Hello"}
```

3. **Register in `main.py`**:
```python
from app.routers import myrouter
app.include_router(myrouter.router, prefix="/api/v1")
```

### Add a Database Model

1. **Create model** in `app/models/mymodel.py`:
```python
from sqlalchemy import Column, String, Integer
from app.models.base import BaseModel

class MyModel(BaseModel):
    __tablename__ = "my_table"
    name = Column(String, nullable=False)
    value = Column(Integer)
```

2. **Create migration**:
```bash
cd src/backend
alembic revision --autogenerate -m "Add MyModel"
alembic upgrade head
```

### Query Database

```python
from app.core.database import SessionLocal
from app.models.user import User

db = SessionLocal()
user = db.query(User).filter(User.email == "test@example.com").first()
db.close()
```

### Add Role-Based Access

```python
from app.core.deps import require_role

@router.post("/admin-only")
async def admin_endpoint(current_user = Depends(require_role("admin"))):
    return {"message": "admin access"}
```

---

## 🧪 Testing Endpoints

### Using Swagger UI (Easiest)
1. Go to http://localhost:8000/docs
2. Click "Authorize" button
3. Login to get access_token
4. Try any endpoint

### Using cURL

```bash
# Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test123456",
    "first_name": "Test",
    "last_name": "User",
    "organization_name": "Test Org",
    "license_grade": "Super Grade"
  }'

# Login (get tokens)
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test123456"
  }'

# Use token (copy access_token from login response)
curl -X GET http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### Using Python

```python
import requests

# Register
response = requests.post(
    "http://localhost:8000/api/v1/auth/register",
    json={
        "email": "test@example.com",
        "password": "test123456",
        "first_name": "Test",
        "last_name": "User",
        "organization_name": "Test Org",
        "license_grade": "Super Grade"
    }
)
print(response.json())

# Login
response = requests.post(
    "http://localhost:8000/api/v1/auth/login",
    json={
        "email": "test@example.com",
        "password": "test123456"
    }
)
token = response.json()["tokens"]["access_token"]

# Use token
headers = {"Authorization": f"Bearer {token}"}
response = requests.get(
    "http://localhost:8000/api/v1/auth/me",
    headers=headers
)
print(response.json())
```

---

## 📊 Database Overview

### 15 Tables

```
organizations          → users (1:many)
organizations          → vendor_profiles (1:1)
organizations          → bids (1:many)
organizations          → analytics_daily (1:many)
users                  → bids (1:many) [created_by]
users                  → bid_approvals (1:many) [approver]
tenders                → bids (1:many)
tenders                → tender_specifications (1:many)
bids                   → bid_items (1:many)
bids                   → bid_approvals (1:many)
bids                   → compliance_checks (1:1)
```

### Key Fields to Remember

```
User:
  - role: admin, bid_manager, finance, approver, viewer
  - is_active: bool (soft delete)
  - organization_id: FK

Bid:
  - status: draft, ready_for_review, approved, submitted, rejected, withdrawn
  - created_by: FK (user who created)
  - reviewed_by: FK (user who approved)
  - is_auto_generated: bool (from AI or manual)

Tender:
  - status: open, closed, completed, cancelled, awaiting_result
  - bid_submission_end_date: critical for eligibility
```

---

## 🔐 Authentication Flow

```
1. User calls POST /auth/register
   ↓
2. Create Organization + User
   ↓
3. Generate JWT tokens (access + refresh)
   ↓
4. Client stores access_token (24h) + refresh_token (7d)
   ↓
5. All requests include: Authorization: Bearer <access_token>
   ↓
6. When access_token expires, use refresh_token to get new one
   ↓
7. POST /auth/refresh returns new access_token
```

---

## 🚀 What's Ready for Session 2

### ✅ Completed
- Database schema (15 tables)
- Authentication (JWT + RBAC)
- 36+ API endpoints
- API documentation
- Docker setup
- Environment configuration

### 🔄 In Progress (Session 2)
- Frontend (React + Redux + Tailwind)
- AI/ML integration (Mistral, OpenAI, Claude)
- Testing (pytest, load tests)
- Deployment (CI/CD, production checklist)

### 📋 Implementation Checklist

**Frontend** (NEW):
- [ ] Create React app with Vite
- [ ] Setup Redux Toolkit
- [ ] Build Auth screens
- [ ] Build Dashboard
- [ ] Build Bid management UI
- [ ] Connect to API

**AI/ML** (NEW):
- [ ] Mistral API wrapper
- [ ] OpenAI API wrapper
- [ ] Claude API wrapper
- [ ] Tender parser
- [ ] Bid generator
- [ ] Cost tracking

**Testing** (NEW):
- [ ] Unit tests
- [ ] Integration tests
- [ ] Load tests
- [ ] Security tests

---

## 📞 Debugging Tips

### Database Issues
```bash
# Connect to PostgreSQL
psql -U govbid_user -d govbid_db -h localhost

# View tables
\dt

# Check user
SELECT * FROM users LIMIT 1;
```

### API Issues
```bash
# Check logs
tail -f src/backend/logs/govbid.log

# Check health
curl http://localhost:8000/health

# View all routes
curl http://localhost:8000/openapi.json | jq '.paths | keys'
```

### Docker Issues
```bash
# View logs
docker logs govbid_backend

# Access container
docker exec -it govbid_backend bash

# Restart all
docker-compose restart

# Reset everything
docker-compose down -v
docker-compose up
```

---

## 🎯 Important Environment Variables

**Must set in `.env`** (in `project-config/`):

```env
# Database
DATABASE_URL=postgresql://govbid_user:govbid_password@postgres:5432/govbid_db

# Security
SECRET_KEY=<generate random 32+ char string>

# Redis
REDIS_URL=redis://redis:6379/0

# AI APIs (for Session 2)
MISTRAL_API_KEY=sk_live_...
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Feature flags
FEATURE_AI_BID_GENERATION=true
FEATURE_RAG_PIPELINE=true
```

---

## 📖 Documentation Structure

```
.
├── README.md                      (Project overview)
├── API_ENDPOINTS.md               (36+ endpoints doc)
├── BUILD_SUMMARY_SESSION_1.md     (What was built)
├── SETUP_INSTRUCTIONS.md          (Setup guide)
├── DEVELOPER_QUICK_START.md       (This file)
├── TECHNICAL_SPEC_GOVBID.md       (Architecture)
├── AI_STRATEGY_COST_OPTIMIZATION.md (AI models)
├── CLAUDE.md                      (Project context)
└── src/backend/
    ├── README.md                  (Backend overview)
    └── alembic/README.md          (Migrations guide)
```

---

## 🆘 If Something Breaks

1. **Check logs**: `docker logs <container_name>`
2. **Check database**: `psql -U govbid_user -d govbid_db -h localhost`
3. **Check API**: `curl http://localhost:8000/health`
4. **Reset everything**: `docker-compose down -v && docker-compose up`
5. **Reinstall deps**: `cd src/backend && poetry install`

---

## 📞 Key Contacts & Resources

- **Codebase**: `/c/AI AGENT FOR EPC CONTRACT`
- **API Docs**: http://localhost:8000/docs
- **Build Status**: `BUILD_SUMMARY_SESSION_1.md`
- **Architecture**: `TECHNICAL_SPEC_GOVBID.md`

---

## ✅ Before You Code (Checklist)

- [ ] Docker running (`docker-compose up`)
- [ ] Database initialized (`alembic upgrade head`)
- [ ] Backend started (`uvicorn main:app --reload`)
- [ ] Health check passing (`curl http://localhost:8000/health`)
- [ ] Swagger UI accessible (`http://localhost:8000/docs`)
- [ ] Understand the 15 database tables
- [ ] Understand the 36+ API endpoints
- [ ] Read `API_ENDPOINTS.md`
- [ ] Read `BUILD_SUMMARY_SESSION_1.md`

---

**You're ready to build!** 🚀

**Session 1**: Backend complete ✅  
**Session 2**: Frontend + AI/ML + Testing  
**Session 3**: DevOps + Deployment

Good luck! 💪
