# GovBid API Endpoints Documentation

**Backend Version**: 1.0.0  
**API Version**: v1  
**Base URL**: `http://localhost:8000/api/v1`  
**Documentation**: http://localhost:8000/docs (Swagger UI)

---

## 📊 API SUMMARY

| Category | Endpoints | Status | Auth |
|----------|-----------|--------|------|
| **Health** | 2 | ✅ Complete | None |
| **Authentication** | 7 | ✅ Complete | JWT |
| **Organizations** | 5 | ✅ Complete | JWT |
| **Vendors** | 4 | ✅ Complete | JWT |
| **Tenders** | 6 | ✅ Complete | JWT |
| **Bids** | 12 | ✅ Complete | JWT |
| **Total** | **36+** | ✅ | Mostly JWT |

---

## 🏥 HEALTH ENDPOINTS

### GET /health
Health check for entire API
```
Status: 200 OK
Response: {
  "status": "ok",
  "app": "GovBid",
  "version": "1.0.0",
  "environment": "development"
}
```

### GET /auth/health
Health check for auth service
```
Status: 200 OK
Response: {
  "status": "ok",
  "service": "auth"
}
```

---

## 🔐 AUTHENTICATION ENDPOINTS

All auth endpoints require no JWT token initially. After login, all other endpoints require `Authorization: Bearer <token>` header.

### POST /auth/register
Register new user and create organization

**Request**:
```json
{
  "email": "user@example.com",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe",
  "organization_name": "Vijaya Electrical",
  "license_grade": "Super Grade"
}
```

**Response**: 201 Created
```json
{
  "success": true,
  "message": "Registration successful",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "admin",
    "is_active": true,
    "is_verified": false
  },
  "tokens": {
    "access_token": "eyJ0...",
    "refresh_token": "eyJ0...",
    "token_type": "bearer",
    "expires_in": 86400
  }
}
```

### POST /auth/login
Login user and get JWT tokens

**Request**:
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response**: 200 OK
```json
{
  "success": true,
  "message": "Login successful",
  "user": { ... },
  "tokens": { ... }
}
```

### POST /auth/refresh
Get new access token using refresh token

**Request**:
```json
{
  "refresh_token": "eyJ0..."
}
```

**Response**: 200 OK
```json
{
  "access_token": "eyJ0...",
  "refresh_token": "eyJ0...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

### POST /auth/logout
Logout current user (client-side token deletion)

**Response**: 200 OK
```json
{
  "success": true,
  "message": "Logged out successfully",
  "user_id": 1
}
```

### GET /auth/me
Get current authenticated user's information

**Response**: 200 OK
```json
{
  "id": 1,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "role": "admin",
  "is_active": true,
  "is_verified": false
}
```

### PUT /auth/password
Change password for current user

**Query Parameters**:
- `old_password`: Current password
- `new_password`: New password (min 8 chars)
- `confirm_password`: Confirmation

**Response**: 200 OK
```json
{
  "success": true,
  "message": "Password changed successfully"
}
```

---

## 🏢 ORGANIZATION ENDPOINTS

### GET /organizations/profile
Get current organization's profile with vendor capabilities

**Response**: 200 OK
```json
{
  "id": 1,
  "name": "Vijaya Electrical",
  "gst_number": "18ABCDE1234F2Z5",
  "email": "info@vijaya.com",
  "phone": "9876543210",
  "license_grade": "Super Grade",
  "subscription_plan": "free",
  "is_active": true,
  "is_verified": false,
  "annual_turnover": 5000000,
  "working_capital": 1000000,
  "vendor_profile": { ... }
}
```

### PUT /organizations/profile
Update organization profile (admin only)

**Request**:
```json
{
  "name": "Vijaya Electrical PVT LTD",
  "email": "newmail@vijaya.com",
  "phone": "9876543211",
  "annual_turnover": 6000000
}
```

**Response**: 200 OK (same as GET)

### GET /organizations/pricing-strategy
Get organization's pricing strategy

**Response**: 200 OK
```json
{
  "strategy_type": "market_based",
  "default_markup_percent": 15.0,
  "min_margin_percent": 5.0,
  "max_margin_percent": 30.0
}
```

### PUT /organizations/pricing-strategy
Update pricing strategy (admin/finance only)

**Request**:
```json
{
  "strategy_type": "cost_plus",
  "default_markup_percent": 20.0,
  "min_margin_percent": 8.0,
  "max_margin_percent": 35.0
}
```

**Response**: 200 OK (same as GET)

### GET /organizations/analytics
Get organization analytics and KPIs (last 7 days)

**Response**: 200 OK
```json
{
  "organization_id": 1,
  "latest_analytics": {
    "date": "2026-04-09T10:30:00",
    "tenders_tracked": 45,
    "tenders_eligible": 38,
    "tenders_bid": 12,
    "bids_created": 12,
    "bids_submitted": 8,
    "bids_won": 2,
    "win_rate_percent": 25.0,
    "average_bid_quality_score": 88.5,
    "ai_bids_generated": 8,
    "estimated_ai_cost": 45.50
  },
  "analytics_last_7_days": [ ... ],
  "total_bids_created": 85,
  "total_bids_submitted": 62,
  "total_bids_won": 15,
  "overall_win_rate_percent": 24.19,
  "average_bid_quality": 87.3,
  "total_ai_cost": 318.75
}
```

### GET /organizations/subscription-status
Get subscription status and expiry info

**Response**: 200 OK
```json
{
  "subscription_plan": "free",
  "subscription_start_date": "2026-04-01T00:00:00",
  "subscription_end_date": "2026-05-01T00:00:00",
  "is_active": true,
  "days_remaining": 21
}
```

---

## 👥 VENDOR PROFILE ENDPOINTS

### GET /vendors/profile
Get current organization's vendor profile

**Response**: 200 OK
```json
{
  "id": 1,
  "organization_id": 1,
  "max_voltage_level": "110kV",
  "min_voltage_level": "11kV",
  "max_power_capacity_mva": 500.0,
  "equipment_experience": "{\"transformers\": true, \"breakers\": true}",
  "total_employees": 250,
  "technical_staff": 45,
  "iso_certified": true,
  "iso_standards": "ISO 9001:2015, ISO 45001:2018",
  "previous_projects_count": 85,
  "client_satisfaction_rating": 4.5
}
```

### POST /vendors/profile
Create vendor profile (admin only)

**Request**:
```json
{
  "max_voltage_level": "110kV",
  "min_voltage_level": "11kV",
  "max_power_capacity_mva": 500.0,
  "total_employees": 250,
  "technical_staff": 45,
  "iso_certified": true,
  "iso_standards": "ISO 9001:2015"
}
```

**Response**: 201 Created (same as GET)

### PUT /vendors/profile
Update vendor profile (admin only)

**Request**: (same as POST)

**Response**: 200 OK

### GET /vendors/capabilities
Get vendor capabilities summary

**Response**: 200 OK
```json
{
  "voltage_levels": ["110kV", "66kV", "33kV", "11kV"],
  "power_capacity": 500.0,
  "equipment_types": ["transformers", "breakers", "insulators"],
  "certifications": ["ISO 9001:2015", "ISO 45001:2018"],
  "past_projects": 85,
  "client_rating": 4.5
}
```

### GET /vendors/comparison
Get capability comparison with market (percentile ranking)

**Response**: 200 OK
```json
{
  "organization_id": 1,
  "your_metrics": {
    "employees": 250,
    "past_projects": 85,
    "client_rating": 4.5,
    "max_capacity_mva": 500.0
  },
  "market_average": {
    "employees": 180,
    "past_projects": 65,
    "client_rating": 4.2
  },
  "percentile_ranking": {
    "employees_percentile": 75.0,
    "projects_percentile": 82.0,
    "rating_percentile": 88.0
  }
}
```

---

## 📋 TENDER ENDPOINTS

### GET /tenders/
List tenders with filtering and pagination

**Query Parameters**:
- `source_portal`: GeM, KPTCL, UPNISHAD (optional)
- `category`: UNSPSC category (optional)
- `voltage_level`: 110kV, 66kV, 33kV, 11kV (optional)
- `status`: open, closed, completed, cancelled (optional)
- `min_value`: Minimum estimated value (optional)
- `max_value`: Maximum estimated value (optional)
- `page`: Page number (default: 1)
- `limit`: Results per page (default: 20, max: 100)
- `sort_by`: created_at, estimated_value, bid_submission_end_date (default: created_at)
- `sort_order`: asc, desc (default: desc)

**Example**: 
```
GET /tenders/?source_portal=GeM&voltage_level=110kV&status=open&page=1&limit=20
```

**Response**: 200 OK
```json
{
  "total_count": 245,
  "page": 1,
  "limit": 20,
  "total_pages": 13,
  "tenders": [
    {
      "id": 1,
      "tender_id": "TENDER-2026-001",
      "title": "Supply and Installation of 110kV Power Transformer",
      "category": "Electrical Equipment",
      "source_portal": "GeM",
      "voltage_level": "110kV",
      "estimated_value": 2500000.0,
      "status": "open",
      "is_active": true,
      "bid_submission_end_date": "2026-04-30T17:00:00",
      "created_at": "2026-04-01T10:00:00"
    },
    ...
  ]
}
```

### GET /tenders/{tender_id}
Get detailed tender information

**Response**: 200 OK
```json
{
  "id": 1,
  "tender_id": "TENDER-2026-001",
  "title": "Supply and Installation of 110kV Power Transformer",
  "description": "...",
  "category": "Electrical Equipment",
  "source_portal": "GeM",
  "voltage_level": "110kV",
  "power_rating": "100 MVA",
  "equipment_type": "Power Transformer",
  "quantity": 1,
  "estimated_value": 2500000.0,
  "min_turnover": 1000000.0,
  "min_experience_years": 5,
  "required_certifications": "ISO 9001, ISO 45001",
  "issue_date": "2026-04-01T00:00:00",
  "bid_submission_start_date": "2026-04-01T00:00:00",
  "bid_submission_end_date": "2026-04-30T17:00:00",
  "bid_opening_date": "2026-05-01T10:00:00",
  "tender_completion_date": "2026-06-30T00:00:00",
  "status": "open",
  "is_active": true,
  "is_bidding_open": true,
  "contact_person": "Mr. Sharma",
  "contact_email": "tenders@portal.gov.in",
  "contact_phone": "1234567890",
  "specifications": [
    {
      "spec_type": "Technical",
      "spec_key": "Power Rating",
      "spec_value": "100 MVA",
      "unit": "MVA",
      "quantity": "1"
    },
    ...
  ]
}
```

### GET /tenders/{tender_id}/match
Check organization's eligibility for tender (AI scoring)

**Response**: 200 OK
```json
{
  "tender_id": 1,
  "tender_title": "Supply and Installation of 110kV Power Transformer",
  "is_eligible": true,
  "eligibility_score": 92.0,
  "matching_reasons": [
    "Turnover (₹50 Cr) meets requirement",
    "Previous projects (85) meets requirement",
    "Super Grade license qualifies for all tenders",
    "Can handle 110kV"
  ],
  "failing_reasons": [],
  "estimated_value": 2500000.0,
  "recommendation": "bid"
}
```

### GET /tenders/search/by-portal/{portal}
Search tenders by specific government portal

**Response**: 200 OK
```json
{
  "portal": "GeM",
  "count": 45,
  "tenders": [ ... ]
}
```

### GET /tenders/open/count
Get count of currently open tenders

**Response**: 200 OK
```json
{
  "open_tenders_count": 127,
  "last_updated": "2026-04-09T15:30:00"
}
```

---

## 💰 BID ENDPOINTS

### GET /bids/
List bids for current organization with pagination

**Query Parameters**:
- `status`: draft, ready_for_review, approved, submitted, rejected, withdrawn
- `page`: Page number (default: 1)
- `limit`: Results per page (default: 20, max: 100)

**Response**: 200 OK
```json
{
  "total_count": 25,
  "page": 1,
  "limit": 20,
  "total_pages": 2,
  "bids": [
    {
      "id": 1,
      "bid_reference_number": "BID-A1B2C3D4E5F6",
      "tender_id": 5,
      "total_bid_value": 2450000.0,
      "final_bid_value": 2450000.0,
      "discount_percent": 0.0,
      "status": "submitted",
      "is_auto_generated": true,
      "generation_model_used": "gpt-4o-mini",
      "compliance_score": 98.5,
      "ai_quality_score": 92.0,
      "estimated_win_probability": 0.78,
      "price_competitiveness_score": 85.5,
      "created_at": "2026-04-08T10:00:00",
      "submission_date": "2026-04-09T14:30:00"
    },
    ...
  ]
}
```

### POST /bids/
Create new bid for a tender

**Request**:
```json
{
  "tender_id": 5,
  "technical_proposal": "We propose to supply...",
  "commercial_proposal": "Price quote: ₹24,50,000...",
  "method_statement": "Our execution methodology...",
  "quality_assurance_plan": "Quality checks at each stage...",
  "total_bid_value": 2450000.0,
  "final_bid_value": 2450000.0,
  "discount_percent": 0.0,
  "delivery_timeline_days": 45,
  "warranty_period_months": 24,
  "items": [
    {
      "item_description": "100 MVA Power Transformer",
      "item_code": "PT-100MVA",
      "hsn_code": "8504",
      "quantity": 1.0,
      "unit": "Each",
      "unit_rate": 2000000.0,
      "gst_rate": 18.0,
      "make_model": "ABB Make",
      "delivery_days": 45
    }
  ]
}
```

**Response**: 201 Created
```json
{
  "id": 1,
  "bid_reference_number": "BID-A1B2C3D4E5F6",
  "tender_id": 5,
  "total_bid_value": 2450000.0,
  "final_bid_value": 2450000.0,
  "discount_percent": 0.0,
  "status": "draft",
  "is_auto_generated": false,
  "technical_proposal": "...",
  "commercial_proposal": "...",
  "items": [ ... ]
}
```

### GET /bids/{bid_id}
Get detailed bid information

**Response**: 200 OK (same as POST response)

### PUT /bids/{bid_id}
Update bid (draft status only)

**Request**: (Same structure as POST, but all fields optional)

**Response**: 200 OK

### POST /bids/{bid_id}/generate-with-ai
Generate bid content using AI

**Request**:
```json
{
  "tender_id": 5,
  "ai_model": "auto",
  "include_method_statement": true,
  "include_qa_plan": true,
  "custom_prompt": "Focus on technical excellence"
}
```

**Response**: 200 OK
```json
{
  "success": true,
  "bid_id": 1,
  "bid_reference_number": "BID-A1B2C3D4E5F6",
  "ai_model_used": "gpt-4o-mini",
  "tokens_used": 1500,
  "estimated_cost": 2.50,
  "generation_time_seconds": 8.5,
  "quality_score": 85.0,
  "message": "Bid generated successfully using GPT-4o Mini"
}
```

### POST /bids/{bid_id}/review
Submit bid for review and approval (draft → ready_for_review)

**Response**: 200 OK
```json
{
  "success": true,
  "bid_id": 1,
  "new_status": "ready_for_review",
  "message": "Bid submitted for review"
}
```

### POST /bids/{bid_id}/approve
Approve bid for submission (approver/admin only)

**Query Parameter**:
- `approval_comments`: Optional comments

**Response**: 200 OK
```json
{
  "success": true,
  "bid_id": 1,
  "new_status": "approved",
  "approved_by": "John Doe",
  "message": "Bid approved successfully"
}
```

### POST /bids/{bid_id}/submit
Submit approved bid to government portal

**Request**:
```json
{
  "final_check_passed": true,
  "submission_notes": "All required documents attached"
}
```

**Response**: 200 OK
```json
{
  "success": true,
  "bid_reference_number": "BID-A1B2C3D4E5F6",
  "submission_status": "confirmed",
  "submission_timestamp": "2026-04-09T14:30:00",
  "portal_reference": "PORTAL-A1B2C3D4E5",
  "error_message": null
}
```

### GET /bids/{bid_id}/compliance
Check bid compliance against tender requirements

**Response**: 200 OK
```json
{
  "technical_compliance": "pass",
  "commercial_compliance": "pass",
  "financial_compliance": "pass",
  "documentation_compliance": "pass",
  "overall_compliance_score": 95.0,
  "compliance_notes": "Bid meets all tender requirements",
  "issues_found": []
}
```

### GET /bids/{bid_id}/predictions
Get ML model predictions for bid (win probability, price competitiveness)

**Response**: 200 OK
```json
{
  "bid_id": 1,
  "win_probability": 0.72,
  "price_competitiveness": 78.5,
  "category_match_score": 90.0,
  "predicted_winner_price_range": {
    "min": 2300000,
    "max": 2600000,
    "avg": 2450000
  },
  "confidence_level": "high"
}
```

### DELETE /bids/{bid_id}
Delete bid (draft status only)

**Response**: 200 OK
```json
{
  "success": true,
  "message": "Bid deleted successfully"
}
```

---

## 🔑 AUTHENTICATION & ROLES

### JWT Token Structure
```
Header: Authorization: Bearer <access_token>
Expiry: 24 hours
Refresh: 7 days
```

### Role-Based Access Control (RBAC)

| Role | Permissions |
|------|------------|
| **admin** | Full access to all endpoints |
| **bid_manager** | Create, edit, submit bids; view analytics |
| **finance** | Review bid pricing; manage pricing strategies |
| **approver** | Approve bids before submission |
| **viewer** | Read-only access to bids and tenders |

### Role-Required Endpoints
- `POST /auth/register` → No role (first user becomes admin)
- `PUT /organizations/profile` → admin
- `PUT /organizations/pricing-strategy` → admin, finance
- `POST /vendors/profile` → admin
- `PUT /vendors/profile` → admin
- `POST /bids/` → admin, bid_manager
- `PUT /bids/{bid_id}` → admin, bid_manager
- `POST /bids/{bid_id}/generate-with-ai` → admin, bid_manager
- `POST /bids/{bid_id}/review` → admin, bid_manager
- `POST /bids/{bid_id}/approve` → admin, approver
- `POST /bids/{bid_id}/submit` → admin, bid_manager

---

## 📈 RESPONSE STATUS CODES

| Code | Meaning |
|------|---------|
| **200** | OK - Request successful |
| **201** | Created - Resource created |
| **400** | Bad Request - Invalid input |
| **401** | Unauthorized - Invalid/missing token |
| **403** | Forbidden - Insufficient permissions |
| **404** | Not Found - Resource doesn't exist |
| **500** | Internal Server Error |

---

## 🔗 COMMON WORKFLOWS

### Workflow 1: Register & Setup Organization
```
1. POST /auth/register → Get tokens
2. POST /vendors/profile → Add capabilities
3. PUT /organizations/pricing-strategy → Set pricing
4. GET /organizations/profile → Verify setup
```

### Workflow 2: Search & Bid on Tender
```
1. GET /tenders/ → Search tenders
2. GET /tenders/{tender_id}/match → Check eligibility
3. POST /bids/ → Create bid
4. POST /bids/{bid_id}/generate-with-ai → Generate with AI (optional)
5. POST /bids/{bid_id}/review → Submit for review
6. POST /bids/{bid_id}/approve → Approve (approver)
7. POST /bids/{bid_id}/submit → Submit to portal
```

### Workflow 3: Monitor Performance
```
1. GET /organizations/analytics → View KPIs
2. GET /bids/?status=submitted → View submitted bids
3. GET /bids/{bid_id}/predictions → Check win probability
4. GET /vendors/comparison → Compare with market
```

---

## 🚀 DEPLOYMENT CHECKLIST

Before going live:
- [ ] Change `SECRET_KEY` to strong random string (32+ chars)
- [ ] Set `API_DEBUG=false`
- [ ] Configure database backups
- [ ] Setup monitoring (Sentry/Datadog)
- [ ] Enable HTTPS/SSL
- [ ] Configure rate limiting
- [ ] Load test (500+ concurrent users)
- [ ] Security audit
- [ ] Integrate with actual government portals

---

**Document Version**: 1.0  
**Last Updated**: April 9, 2026 (Session 1 Complete)  
**API Endpoints**: 36+  
**Models**: 15 tables  
**Schemas**: 15+ Pydantic models  
**Owner**: Tech Lead
