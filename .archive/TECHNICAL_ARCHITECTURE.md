# TenderBot: Technical Architecture & Implementation Guide

**Version**: 1.0  
**Last Updated**: April 9, 2026  
**Status**: Ready for Development

---

## Table of Contents

1. [System Architecture Overview](#1-system-architecture-overview)
2. [Technology Stack](#2-technology-stack)
3. [Database Design](#3-database-design)
4. [API Architecture](#4-api-architecture)
5. [Frontend Architecture](#5-frontend-architecture)
6. [AI/ML Integration](#6-aiml-integration)
7. [Security & Compliance](#7-security--compliance)
8. [Deployment & DevOps](#8-deployment--devops)
9. [Scalability Strategy](#9-scalability-strategy)
10. [Development Roadmap](#10-development-roadmap)

---

## 1. System Architecture Overview

### 1.1 High-Level Architecture

```
                           ┌────────────────────────────────┐
                           │     External Data Sources      │
                           │ ┌────────┬────────┬──────────┐ │
                           │ │  GeM   │ KPTCL │ Portals  │ │
                           │ └────────┴────────┴──────────┘ │
                           └────────────────┬─────────────────┘
                                            │
                                   Data Ingestion Pipeline
                                            │
        ┌───────────────────────────────────┼───────────────────────────┐
        │                                   │                           │
        │                          TenderBot Platform                    │
        │                                                               │
        │  ┌─────────────────┬──────────────────┬─────────────────┐    │
        │  │                 │                  │                 │    │
        │  ▼                 ▼                  ▼                 ▼    │
        │┌────────────┐  ┌──────────┐  ┌────────────────┐  ┌─────────┐│
        ││  Frontend  │  │  Backend │  │  AI/ML Engine  │  │Analytics││
        ││  Layer     │  │  Services│  │  (Claude API)  │  │ Engine  ││
        ││            │  │          │  │                │  │         ││
        ││ • React.js │  │ • FastAPI│  │ • Bid Genie   │  │ • Win % ││
        ││ • Next.js  │  │ • Node.js│  │ • Smart Match │  │ • Trends││
        ││ • Mobile   │  │ • Celery │  │ • Compliance  │  │ • ROI   ││
        ││   (RN)     │  │ • Redis  │  │   Checker     │  │ • Margin││
        │└────────────┘  └──────────┘  └────────────────┘  └─────────┘│
        │       │               │                │                │    │
        │       └───────────────┼────────────────┼────────────────┘    │
        │                       │                │                     │
        │  ┌────────────────────▼────────────────▼──────────────────┐  │
        │  │                  Data Layer                           │  │
        │  │  ┌──────────────┬──────────────┬──────────────────┐  │  │
        │  │  │  PostgreSQL  │    Redis     │     AWS S3       │  │  │
        │  │  │              │    (Cache)   │   (Documents)    │  │  │
        │  │  │ • Companies  │              │                  │  │  │
        │  │  │ • Tenders    │              │ • PDFs           │  │  │
        │  │  │ • Bids       │              │ • Uploads        │  │  │
        │  │  │ • Users      │              │ • Backups        │  │  │
        │  │  │ • Analytics  │              │                  │  │  │
        │  │  └──────────────┴──────────────┴──────────────────┘  │  │
        │  └──────────────────────────────────────────────────────┘  │
        │                                                               │
        └───────────────────────────────────────────────────────────────┘
                                    │
        ┌───────────────────────────┼───────────────────────────┐
        │                           │                           │
        ▼                           ▼                           ▼
    ┌─────────┐            ┌──────────────┐           ┌─────────────┐
    │ Email   │            │ Notifications│           │  Analytics  │
    │Webhooks │            │  Engine      │           │  Dashboards │
    │         │            │  (SMS/Push)  │           │             │
    └─────────┘            └──────────────┘           └─────────────┘
```

### 1.2 Core Principles

1. **Multi-Tenancy**: Complete data isolation between contractors
2. **Modularity**: Independent services can scale separately
3. **Extensibility**: Easy integration of new tender portals
4. **Reliability**: 99.9% uptime SLA, automatic failover
5. **Security**: Encryption, audit logs, compliance-first design

---

## 2. Technology Stack

### 2.1 Tech Stack Selection Matrix

| Layer | Technology | Rationale | Alternatives |
|-------|-----------|-----------|--------------|
| **Frontend** | React.js 18+ | Fast, component-based, large ecosystem | Vue.js, Angular |
| **State Mgmt** | Redux Toolkit | Predictable state, dev tools | Zustand, Jotai |
| **Styling** | Tailwind CSS | Utility-first, highly customizable | Material-UI, Bootstrap |
| **Mobile** | React Native | Code sharing with web, large community | Flutter, Native |
| **Backend API** | FastAPI (Python) | Fast, async-first, built-in docs | Flask, Django, Express |
| **Job Queue** | Celery + Redis | Distributed task queue, reliable | RQ, Bull |
| **Real-time** | WebSockets (Socket.io) | Instant notifications, live updates | Server-Sent Events |
| **Database** | PostgreSQL 14+ | ACID, multi-tenant isolation, JSON support | MySQL, Oracle |
| **Cache** | Redis 7+ | In-memory, pub/sub, session mgmt | Memcached |
| **File Storage** | AWS S3 | Durable, scalable, integrates with AWS | GCS, MinIO |
| **AI/LLM** | Claude API (Anthropic) | State-of-the-art, specialized for business | GPT-4, LLaMA |
| **Auth** | Auth0 / AWS Cognito | Enterprise SSO, OIDC, MFA | Keycloak, Firebase Auth |
| **Hosting** | AWS (ECS, RDS, Lambda) | Scalable, reliable, compliance-ready | GCP, Azure, DigitalOcean |
| **CI/CD** | GitHub Actions | Integrated, free for public repos | GitLab CI, Jenkins |
| **Monitoring** | DataDog / New Relic | APM, logs, traces, alerts | Prometheus, ELK |
| **Analytics** | Mixpanel / Amplitude | Behavioral analytics, funnels | Segment, Heap |

---

## 3. Database Design

### 3.1 Database Schema (PostgreSQL)

```sql
-- SCHEMA: tenderbot_db

-- ═════════════════════════════════════════════════════════════
-- USERS & AUTHENTICATION
-- ═════════════════════════════════════════════════════════════

CREATE TABLE organizations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL UNIQUE,
    gst_number VARCHAR(15) UNIQUE,
    license_grade VARCHAR(50), -- "Super", "Grade-1", "Grade-2", "Grade-3"
    turnover_3yr DECIMAL(15, 2),
    hq_city VARCHAR(100),
    hq_state VARCHAR(50),
    phone VARCHAR(20),
    website VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    subscription_status VARCHAR(50), -- "active", "trial", "suspended"
    subscription_plan VARCHAR(50), -- "starter", "professional", "enterprise"
    subscription_expires_at TIMESTAMP
);

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    email VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(255),
    phone VARCHAR(20),
    password_hash VARCHAR(255),
    role VARCHAR(50), -- "admin", "bid_manager", "finance", "viewer"
    is_active BOOLEAN DEFAULT TRUE,
    last_login TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ═════════════════════════════════════════════════════════════
-- COMPANY PROFILE & CAPABILITIES
-- ═════════════════════════════════════════════════════════════

CREATE TABLE company_capabilities (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    voltage_levels TEXT[], -- {"110kV", "66kV", "33kV"}
    equipment_types TEXT[], -- {"Transformers", "CBs", "Switchgear"}
    max_concurrent_projects INT,
    lead_time_days INT,
    available_capital DECIMAL(15, 2),
    certifications TEXT[], -- {"ISO 9001", "ISO 45001"}
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE pricing_strategy (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    markup_percentage DECIMAL(5, 2), -- e.g., 10.00
    min_margin_percentage DECIMAL(5, 2),
    labour_cost_percentage DECIMAL(5, 2),
    contingency_percentage DECIMAL(5, 2),
    gst_treatment VARCHAR(50), -- "included", "separate"
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ═════════════════════════════════════════════════════════════
-- DOCUMENTS & CERTIFICATIONS
-- ═════════════════════════════════════════════════════════════

CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    document_type VARCHAR(100), -- "gst_cert", "license", "insurance", etc.
    file_name VARCHAR(255),
    s3_path VARCHAR(500),
    file_size INT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expiry_date DATE,
    status VARCHAR(50), -- "active", "expired", "pending_verification"
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE project_references (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    project_name VARCHAR(255),
    client_name VARCHAR(255),
    project_value DECIMAL(15, 2),
    voltage_level VARCHAR(50),
    completion_date DATE,
    scope_of_work TEXT,
    photo_s3_path VARCHAR(500),
    certificate_s3_path VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ═════════════════════════════════════════════════════════════
-- TENDERS
-- ═════════════════════════════════════════════════════════════

CREATE TABLE tenders (
    id SERIAL PRIMARY KEY,
    tender_id VARCHAR(100) NOT NULL UNIQUE, -- e.g., "GeM-2026-12345"
    source_portal VARCHAR(100), -- "gem", "kptcl", "tn_portal", etc.
    title VARCHAR(500),
    description TEXT,
    scope_of_work TEXT,
    
    -- Specifications
    voltage_levels VARCHAR(100)[],
    equipment_types VARCHAR(100)[],
    estimated_value DECIMAL(15, 2),
    project_location VARCHAR(200),
    
    -- Timeline
    published_date DATE,
    bid_closure_date DATE,
    result_date DATE,
    execution_timeline_months INT,
    
    -- Eligibility
    min_turnover DECIMAL(15, 2),
    required_license_grade VARCHAR(50),
    required_experience_years INT,
    pq_criteria JSONB, -- Flexible structure for varying criteria
    
    -- Raw Data
    raw_tender_text TEXT,
    source_url VARCHAR(500),
    pdf_link VARCHAR(500),
    
    -- Status
    status VARCHAR(50) DEFAULT 'active', -- "active", "closed", "awarded", "cancelled"
    bidder_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tenders_bid_closure ON tenders(bid_closure_date);
CREATE INDEX idx_tenders_source_portal ON tenders(source_portal);

CREATE TABLE tender_specifications (
    id SERIAL PRIMARY KEY,
    tender_id INT REFERENCES tenders(id),
    spec_category VARCHAR(100), -- "equipment", "compliance", "delivery", etc.
    spec_key VARCHAR(255),
    spec_value VARCHAR(1000),
    is_mandatory BOOLEAN
);

-- ═════════════════════════════════════════════════════════════
-- BIDS
-- ═════════════════════════════════════════════════════════════

CREATE TABLE bids (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    tender_id INT REFERENCES tenders(id),
    
    -- Status workflow
    status VARCHAR(50) DEFAULT 'draft', -- "draft", "under_review", "approved", "submitted", "won", "lost", "cancelled"
    current_approver_id INT REFERENCES users(id),
    
    -- Costing
    material_cost DECIMAL(15, 2),
    labour_cost DECIMAL(15, 2),
    contingency_cost DECIMAL(15, 2),
    markups DECIMAL(15, 2),
    subtotal DECIMAL(15, 2),
    gst_amount DECIMAL(15, 2),
    final_bid_amount DECIMAL(15, 2),
    
    -- Margin Analysis
    profit_margin_amount DECIMAL(15, 2),
    profit_margin_percentage DECIMAL(5, 2),
    
    -- Metadata
    created_by INT REFERENCES users(id),
    submitted_at TIMESTAMP,
    submitted_by INT REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE bid_items (
    id SERIAL PRIMARY KEY,
    bid_id INT REFERENCES bids(id),
    item_name VARCHAR(255),
    description TEXT,
    quantity DECIMAL(10, 2),
    unit VARCHAR(50), -- "Each", "Set", "Pair", "Lot"
    unit_rate DECIMAL(15, 2),
    total_amount DECIMAL(15, 2),
    notes TEXT,
    source VARCHAR(100) -- "master_prices", "custom", "company_rates"
);

CREATE TABLE bid_approvals (
    id SERIAL PRIMARY KEY,
    bid_id INT REFERENCES bids(id),
    approver_id INT REFERENCES users(id),
    approval_level INT, -- 1: PM, 2: Finance, 3: Admin
    approval_status VARCHAR(50), -- "pending", "approved", "rejected"
    comments TEXT,
    approved_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE bid_documents (
    id SERIAL PRIMARY KEY,
    bid_id INT REFERENCES bids(id),
    document_type VARCHAR(100), -- "method_statement", "qa_plan", "mobilization", etc.
    file_name VARCHAR(255),
    s3_path VARCHAR(500),
    is_generated BOOLEAN, -- TRUE if auto-generated, FALSE if manual upload
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ═════════════════════════════════════════════════════════════
-- RESULTS & ANALYTICS
-- ═════════════════════════════════════════════════════════════

CREATE TABLE tender_results (
    id SERIAL PRIMARY KEY,
    tender_id INT REFERENCES tenders(id),
    org_id INT REFERENCES organizations(id),
    bid_id INT REFERENCES bids(id),
    
    -- Result
    outcome VARCHAR(50), -- "won", "lost", "rejected", "withdrawn", "awaiting"
    result_reason TEXT,
    winning_bid_amount DECIMAL(15, 2),
    placement_rank INT,
    
    -- PO Details
    po_number VARCHAR(100),
    po_amount DECIMAL(15, 2),
    po_date DATE,
    project_start_date DATE,
    project_end_date DATE,
    
    -- Performance
    actual_margin DECIMAL(15, 2),
    status VARCHAR(50), -- "pending", "completed", "ongoing"
    
    resulted_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE analytics_monthly (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    year INT,
    month INT,
    
    -- Bid Metrics
    bids_created INT,
    bids_submitted INT,
    bids_won INT,
    win_rate DECIMAL(5, 2),
    
    -- Value Metrics
    total_bid_value DECIMAL(15, 2),
    won_bid_value DECIMAL(15, 2),
    avg_margin_percentage DECIMAL(5, 2),
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ═════════════════════════════════════════════════════════════
-- AUDIT & COMPLIANCE
-- ═════════════════════════════════════════════════════════════

CREATE TABLE audit_logs (
    id SERIAL PRIMARY KEY,
    org_id INT REFERENCES organizations(id),
    user_id INT REFERENCES users(id),
    action VARCHAR(255), -- "bid_created", "bid_submitted", "bid_won", etc.
    entity_type VARCHAR(100), -- "bid", "tender", "document"
    entity_id INT,
    old_values JSONB,
    new_values JSONB,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_logs_org_id ON audit_logs(org_id);
CREATE INDEX idx_audit_logs_created_at ON audit_logs(created_at);
```

### 3.2 Multi-Tenancy Strategy

```
Row-Level Security (RLS) Implementation:

CREATE POLICY select_same_org ON bids
    FOR SELECT
    USING (org_id = current_setting('app.current_org_id')::INT);

CREATE POLICY update_same_org ON bids
    FOR UPDATE
    USING (org_id = current_setting('app.current_org_id')::INT);

Benefits:
- Automatic data isolation at DB level
- No risk of data leakage
- Enforced at query time (not application level)
- Compliance-ready
```

---

## 4. API Architecture

### 4.1 API Structure (FastAPI)

```python
# Main API Routes Structure

/api/v1/
├── /auth/
│   ├── POST /signup            # New contractor registration
│   ├── POST /login             # User login (JWT)
│   ├── POST /refresh-token     # Token refresh
│   └── POST /logout            # Logout
│
├── /organizations/
│   ├── GET /profile            # Get company profile
│   ├── PUT /profile            # Update company profile
│   ├── GET /capabilities       # Get company capabilities
│   ├── PUT /capabilities       # Update capabilities
│   ├── POST /documents         # Upload documents
│   ├── DELETE /documents/{id}  # Delete document
│   └── GET /analytics          # Company analytics dashboard
│
├── /tenders/
│   ├── GET /                   # List tenders (paginated, filtered)
│   ├── GET /{id}               # Get tender details
│   ├── GET /{id}/match         # Get match score for this org
│   ├── GET /{id}/compliance    # Check PQ eligibility
│   ├── POST /search            # Advanced search with filters
│   └── POST /subscribe         # Subscribe to tender alerts
│
├── /bids/
│   ├── GET /                   # List all bids (by org)
│   ├── GET /{id}               # Get bid details
│   ├── POST /                  # Create new bid
│   ├── POST /{id}/generate     # AI-generate bid document
│   ├── PUT /{id}               # Update bid (cost, items, etc)
│   ├── POST /{id}/submit       # Submit bid to portal
│   ├── POST /{id}/approve      # Approve bid (by approver)
│   ├── POST /{id}/reject       # Reject bid with comments
│   ├── DELETE /{id}            # Delete draft bid
│   ├── GET /{id}/pdf           # Download bid PDF
│   └── POST /{id}/track        # Track bid status
│
├── /boq/
│   ├── POST /generate          # AI BOQ generation from tender
│   ├── GET /master-prices      # Get master pricing
│   ├── POST /estimate-cost     # Calculate cost estimate
│   └── POST /validate-items    # Validate BOQ items
│
├── /documents/
│   ├── POST /upload            # Upload document (async)
│   ├── GET /list               # List documents by type
│   ├── GET /{id}/download      # Download document
│   ├── DELETE /{id}            # Delete document
│   └── POST /{id}/verify       # Trigger verification
│
├── /team/
│   ├── GET /members            # List team members
│   ├── POST /invite            # Invite team member
│   ├── PUT /{user_id}/role     # Change user role
│   ├── DELETE /{user_id}       # Remove user
│   └── POST /permissions       # Configure permissions
│
├── /analytics/
│   ├── GET /dashboard          # KPI dashboard
│   ├── GET /win-loss           # Win/loss analysis
│   ├── GET /margin-analysis    # Margin trends
│   ├── GET /tender-pipeline    # Upcoming tenders
│   └── GET /export             # Export reports (CSV/PDF)
│
├── /webhooks/
│   ├── POST /tender-new        # New tender published
│   ├── POST /bid-result        # Tender result notification
│   └── POST /payment-status    # Subscription payment status
│
└── /health/
    ├── GET /                   # Health check
    └── GET /metrics            # Prometheus metrics
```

### 4.2 Authentication & Authorization

```python
# JWT Token Structure
{
  "sub": "user_id",
  "org_id": "org_id",
  "role": "bid_manager",
  "email": "manager@vijaya.com",
  "exp": 1234567890,
  "iat": 1234567000
}

# Role-Based Access Control (RBAC)
PERMISSIONS = {
    "admin": [
        "view_all_bids",
        "approve_bids",
        "manage_team",
        "manage_company_profile",
        "access_analytics",
        "manage_subscription"
    ],
    "bid_manager": [
        "create_bids",
        "edit_draft_bids",
        "submit_bids",
        "view_own_bids",
        "view_analytics"
    ],
    "finance": [
        "view_bids",
        "approve_bid_cost",
        "view_analytics",
        "access_financial_reports"
    ],
    "viewer": [
        "view_bids",
        "view_tenders",
        "view_analytics"
    ]
}
```

---

## 5. Frontend Architecture

### 5.1 React Project Structure

```
tenderbot-web/
├── public/
├── src/
│   ├── components/
│   │   ├── Auth/
│   │   │   ├── LoginForm.jsx
│   │   │   ├── SignupForm.jsx
│   │   │   └── OTPVerification.jsx
│   │   │
│   │   ├── Dashboard/
│   │   │   ├── KPIDashboard.jsx
│   │   │   ├── WinLossChart.jsx
│   │   │   └── ActivityFeed.jsx
│   │   │
│   │   ├── Tenders/
│   │   │   ├── TenderList.jsx
│   │   │   ├── TenderDetail.jsx
│   │   │   ├── MatchScore.jsx
│   │   │   └── ComplianceChecker.jsx
│   │   │
│   │   ├── Bids/
│   │   │   ├── BidCreate.jsx
│   │   │   ├── BidEditor.jsx
│   │   │   ├── BOQTable.jsx
│   │   │   ├── CostEstimator.jsx
│   │   │   ├── ApprovalFlow.jsx
│   │   │   └── BidTracker.jsx
│   │   │
│   │   ├── Company/
│   │   │   ├── ProfileForm.jsx
│   │   │   ├── CapabilityMatrix.jsx
│   │   │   ├── PricingStrategy.jsx
│   │   │   └── DocumentManager.jsx
│   │   │
│   │   ├── Team/
│   │   │   ├── TeamMemberList.jsx
│   │   │   ├── InviteForm.jsx
│   │   │   └── PermissionManager.jsx
│   │   │
│   │   ├── Common/
│   │   │   ├── Header.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── Modal.jsx
│   │   │   ├── Toast.jsx
│   │   │   └── LoadingSpinner.jsx
│   │   │
│   │   └── Analytics/
│   │       ├── WinRateChart.jsx
│   │       ├── MarginAnalysis.jsx
│   │       └── ExportReport.jsx
│   │
│   ├── pages/
│   │   ├── Dashboard.jsx
│   │   ├── TenderListPage.jsx
│   │   ├── BidCreatePage.jsx
│   │   ├── AnalyticsPage.jsx
│   │   ├── ProfilePage.jsx
│   │   └── SettingsPage.jsx
│   │
│   ├── services/
│   │   ├── api.js              # Axios instance
│   │   ├── authService.js      # Auth APIs
│   │   ├── tenderService.js    # Tender APIs
│   │   ├── bidService.js       # Bid APIs
│   │   └── analyticsService.js # Analytics APIs
│   │
│   ├── store/
│   │   ├── slices/
│   │   │   ├── authSlice.js
│   │   │   ├── tenderSlice.js
│   │   │   ├── bidSlice.js
│   │   │   ├── organizationSlice.js
│   │   │   └── analyticsSlice.js
│   │   └── store.js            # Redux store config
│   │
│   ├── hooks/
│   │   ├── useAuth.js
│   │   ├── useTenders.js
│   │   ├── useBids.js
│   │   └── useAnalytics.js
│   │
│   ├── utils/
│   │   ├── formatters.js
│   │   ├── validators.js
│   │   ├── constants.js
│   │   └── helpers.js
│   │
│   ├── styles/
│   │   ├── globals.css
│   │   ├── tailwind.config.js
│   │   └── theme.js
│   │
│   ├── App.jsx
│   └── index.jsx
│
├── package.json
└── .env.example
```

### 5.2 Key UI Components

```jsx
// Example: Bid Creator Component
<BidCreator>
  ├── <TenderSelector />         // Choose tender
  ├── <BOQGenerator />            // Auto-generate or edit BOQ
  ├── <CostEstimator />           // Calculate costs
  ├── <ComplianceDocUpload />     // Add compliance docs
  ├── <ApprovalRouter />          // Send for approval
  └── <PreviewPDF />              // Preview before submit

// Example: Tender Matcher
<TenderMatcher>
  ├── <VoltageLevelMatch />       // Check voltage match
  ├── <EquipmentTypeMatch />      // Check equipment
  ├── <TurnoverValidator />       // Check financial eligibility
  ├── <PQChecker />               // PQ criteria validation
  └── <RiskScorer />              // Overall risk assessment
```

---

## 6. AI/ML Integration

### 6.1 Claude API Integration Points

```python
# 1. TENDER PARSING
def parse_tender_content(tender_text: str) -> dict:
    """
    Use Claude to extract structured data from unstructured tender text
    
    Input: Raw tender PDF/email content
    Output: {
        "title": "...",
        "scope": "...",
        "specifications": [...],
        "timeline": {...},
        "eligibility_criteria": {...},
        "estimated_value": {...}
    }
    """
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=4000,
        messages=[{
            "role": "user",
            "content": f"""
            Extract structured information from this tender:
            {tender_text}
            
            Return JSON with: title, scope, voltage_levels, equipment_types, 
            timeline, eligibility, estimated_value, compliance_requirements
            """
        }]
    )
    return json.loads(response.content[0].text)

# 2. BOQ GENERATION
def generate_boq_from_specs(specs: dict, company_rates: dict) -> list:
    """
    Generate Bill of Quantities from tender specs
    Uses Claude + master price database
    """
    prompt = f"""
    Based on these tender specifications:
    {json.dumps(specs)}
    
    And company pricing rates:
    {json.dumps(company_rates)}
    
    Generate a detailed BOQ with:
    - Item name/description
    - Quantity
    - Unit (Each, Set, Lot, Pair)
    - Unit rate from master prices
    - Total cost
    
    Return as JSON array
    """
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=3000,
        messages=[{"role": "user", "content": prompt}]
    )
    return json.loads(response.content[0].text)

# 3. COMPLIANCE CHECKING
def validate_bid_compliance(bid_data: dict, tender_specs: dict) -> dict:
    """
    AI-powered validation against compliance requirements
    """
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2000,
        messages=[{
            "role": "user",
            "content": f"""
            Check if this bid meets tender requirements:
            
            Tender Requirements:
            {json.dumps(tender_specs)}
            
            Bid Submitted:
            {json.dumps(bid_data)}
            
            Validate and return:
            - Compliant: true/false
            - Missing items: [...]
            - Warnings: [...]
            - Recommendations: [...]
            """
        }]
    )
    return json.loads(response.content[0].text)

# 4. METHOD STATEMENT GENERATION
def generate_method_statement(project_spec: dict, company_profile: dict) -> str:
    """
    Auto-generate professional method statement
    """
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2000,
        messages=[{
            "role": "user",
            "content": f"""
            Generate a professional Method Statement for this project:
            
            Project: {project_spec['title']}
            Scope: {project_spec['scope']}
            Timeline: {project_spec['timeline']} months
            Company: {company_profile['name']}
            Experience: {company_profile['similar_projects']}
            
            Include sections:
            - Approach & Methodology
            - Team Structure & Responsibilities
            - Project Timeline & Milestones
            - Quality Assurance
            - Risk Management
            - Safety Measures
            
            Format as professional document text (not JSON)
            """
        }]
    )
    return response.content[0].text

# 5. CAPABILITY MATCHING
def match_tender_to_company(tender: dict, company: dict) -> float:
    """
    AI-powered matching: tender specs vs company capabilities
    Returns match score 0-100
    """
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=500,
        messages=[{
            "role": "user",
            "content": f"""
            Rate how well this company matches this tender (0-100 score):
            
            Tender Specs:
            - Voltage Levels: {tender['voltage_levels']}
            - Equipment: {tender['equipment_types']}
            - Value: {tender['estimated_value']}
            - Location: {tender['location']}
            
            Company Capabilities:
            - Specializations: {company['specializations']}
            - Max Project Value: {company['max_project_value']}
            - Experience: {company['years_of_experience']}
            - Past 10 Projects: {company['recent_projects']}
            
            Return only a JSON: {{"score": 95, "reason": "..."}}
            """
        }]
    )
    data = json.loads(response.content[0].text)
    return data['score']

# 6. RISK ASSESSMENT
def assess_bid_risk(bid: dict, tender: dict, company: dict) -> dict:
    """
    Identify risks in the bid strategy
    """
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1500,
        messages=[{
            "role": "user",
            "content": f"""
            Assess risks for this bid:
            
            Tender: {tender['title']}
            Timeline: {tender['timeline']} days to bid closure
            Estimated Value: {tender['estimated_value']}
            
            Company: {company['name']}
            Working Capital: {company['available_capital']}
            Team Size: {company['team_size']}
            
            Bid Strategy:
            Bid Amount: {bid['bid_amount']}
            Profit Margin: {bid['margin_percentage']}%
            
            Return JSON with:
            - Risk Level: "low" | "medium" | "high"
            - Risks: [list of specific risks]
            - Recommendations: [list of mitigation strategies]
            """
        }]
    )
    return json.loads(response.content[0].text)
```

### 6.2 Prompt Engineering Best Practices

```python
# SYSTEM PROMPT for all tender-related queries
TENDER_SYSTEM_PROMPT = """
You are an expert in Indian electrical contracting and government procurement.
You specialize in:
- Understanding high-voltage electrical equipment specifications
- Indian government tender requirements and compliance
- Cost estimation and BOQ creation
- Risk assessment for infrastructure projects
- Writing professional technical documents

Context:
- All projects use Indian electrical standards (IS 1361, KVPP, etc.)
- Voltages: 110kV, 66kV, 33kV, 11kV
- Equipment: Transformers, Circuit Breakers, Switchgear, Reactors, Capacitors
- Timeline: Analysis must consider project execution timelines
- Cost: Consider material + labor + logistics + overheads

Always provide structured, actionable responses suitable for professional bidding.
"""

# Few-shot examples for BOQ generation
BOQ_EXAMPLES = [
    {
        "input": "Supply and install 100 MVA, 110/33kV power transformer with OIL-IMSD cooling",
        "output": [
            {"item": "Power Transformer 100 MVA", "qty": 1, "unit": "Each", "rate": 2500000},
            {"item": "Transportation", "qty": 1, "unit": "Lot", "rate": 150000}
        ]
    }
]
```

---

## 7. Security & Compliance

### 7.1 Security Measures

```yaml
AUTHENTICATION:
  - OAuth 2.0 + JWT tokens
  - Password: bcrypt hashing (salt rounds: 12)
  - MFA: TOTP support (Google Authenticator)
  - Session timeout: 30 minutes of inactivity
  - Device fingerprinting for suspicious logins

ENCRYPTION:
  - Data at Rest: AES-256
  - Data in Transit: TLS 1.3
  - Database: Column-level encryption for sensitive data
  - File Storage: S3 server-side encryption

DATA ISOLATION (Multi-Tenancy):
  - Row-Level Security (RLS) in PostgreSQL
  - Separate schemas per organization (optional)
  - No cross-org data visibility at DB level
  - API layer validation of org_id on every request

AUDIT & COMPLIANCE:
  - All actions logged: WHO, WHAT, WHEN, WHERE
  - GST Certificate Verification
  - License Grade Validation
  - Debarment list check (periodic)
  - GDPR-compliant data deletion (upon request)

API SECURITY:
  - Rate limiting: 100 requests/minute per API key
  - SQL injection prevention: Parameterized queries
  - XSS prevention: Input sanitization, CSP headers
  - CSRF protection: CSRF tokens on state-changing operations
  - CORS policy: Whitelist specific domains

DEPLOYMENT SECURITY:
  - Secrets management: AWS Secrets Manager
  - Network isolation: VPC, security groups
  - WAF: AWS WAF for DDoS protection
  - SSL/TLS certificates: Auto-renewal
  - Regular penetration testing (quarterly)
```

### 7.2 Compliance Checklist

- [ ] GST Compliance: Verify GST registration status
- [ ] License Verification: Confirm electrical contractor license grade
- [ ] Debarment Check: Cross-reference against government blacklists
- [ ] Data Privacy: GDPR compliance, data retention policies
- [ ] Tender Compliance: Submissions must meet government standards
- [ ] Accessibility: WCAG 2.1 AA compliance
- [ ] Security: SOC 2 Type II certification (target: Year 2)

---

## 8. Deployment & DevOps

### 8.1 Infrastructure as Code (Terraform)

```hcl
# AWS infrastructure for TenderBot

# RDS PostgreSQL
resource "aws_rds_cluster_instance" "tenderbot" {
  cluster_identifier = "tenderbot-cluster"
  instance_class     = "db.r6g.large"
  engine              = "aurora-postgresql"
  publicly_accessible = false
  
  backup_retention_period = 30
  deletion_protection     = true
}

# S3 for documents
resource "aws_s3_bucket" "tenderbot_docs" {
  bucket              = "tenderbot-documents"
  versioning_enabled  = true
  server_side_encryption_configuration {
    rule {
      apply_server_side_encryption_by_default {
        sse_algorithm = "AES256"
      }
    }
  }
  lifecycle_rule {
    expiration {
      days = 2555  # 7 years
    }
  }
}

# ECS for containerized services
resource "aws_ecs_cluster" "tenderbot" {
  name = "tenderbot-cluster"
  capacity_providers = ["FARGATE", "FARGATE_SPOT"]
}

# Load Balancer
resource "aws_alb" "tenderbot" {
  name            = "tenderbot-alb"
  internal        = false
  security_groups = [aws_security_group.alb.id]
}
```

### 8.2 CI/CD Pipeline (GitHub Actions)

```yaml
# .github/workflows/deploy.yml

name: Deploy TenderBot

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: npm test
      - name: Run linting
        run: npm run lint
      - name: Security scan
        run: npm audit

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v3
      - name: Build Docker image
        run: docker build -t tenderbot:${{ github.sha }} .
      - name: Push to ECR
        run: aws ecr push tenderbot:${{ github.sha }}
      - name: Deploy to ECS
        run: aws ecs update-service --cluster tenderbot --service main --force-new-deployment
      - name: Health check
        run: curl https://api.tenderbot.com/health
```

---

## 9. Scalability Strategy

### 9.1 Performance Targets

| Metric | Target | Current | Solution |
|--------|--------|---------|----------|
| Page Load Time | <2s | TBD | CDN, minification, lazy loading |
| API Response | <500ms | TBD | Caching, optimization |
| Concurrent Users | 1,000+ | TBD | Load balancing, auto-scaling |
| Database Queries | <100ms avg | TBD | Indexing, query optimization |
| File Upload | 100MB | TBD | S3 multipart upload |

### 9.2 Scaling Plan

```
PHASE 1 (0-500 Users):
- Single RDS instance (r6g.large)
- ECS with 2-3 tasks
- Redis cache (small)
- Estimated cost: ₹2-3 lakhs/month

PHASE 2 (500-2000 Users):
- RDS read replicas for analytics
- ECS auto-scaling (5-10 tasks)
- Redis cluster
- CDN for static assets
- Estimated cost: ₹5-8 lakhs/month

PHASE 3 (2000+ Users):
- Multi-region deployment
- RDS Aurora with auto-scaling
- Kubernetes (EKS) instead of ECS
- ElastiCache cluster
- Dedicated analytics DB
- Estimated cost: ₹15-20 lakhs/month
```

---

## 10. Development Roadmap

### Sprint 1 (Week 1-2): Foundation
- [ ] Project setup (React, FastAPI, PostgreSQL)
- [ ] Auth system (signup, login, JWT)
- [ ] Database schema
- [ ] Basic API endpoints

### Sprint 2 (Week 3-4): Core Features
- [ ] Company profile management
- [ ] Tender model + database
- [ ] Manual tender input
- [ ] BOQ basic generation

### Sprint 3 (Week 5-6): Intelligence
- [ ] Claude API integration
- [ ] AI tender parsing
- [ ] Capability matching
- [ ] Cost estimation

### Sprint 4 (Week 7-8): Workflows
- [ ] Approval workflow
- [ ] PDF generation
- [ ] Submission tracking
- [ ] Analytics dashboard

### Sprint 5 (Week 9-10): Integration & Polish
- [ ] GeM API integration
- [ ] Alerts & notifications
- [ ] Mobile app
- [ ] Performance optimization

### Sprint 6 (Week 11-12): Launch
- [ ] UAT with beta customers
- [ ] Bug fixes
- [ ] Documentation
- [ ] Deployment to production

---

## Conclusion

This technical architecture provides:
✓ Scalable multi-tenant platform
✓ Secure, compliant system
✓ AI-powered intelligence
✓ Extensible for new features
✓ Production-ready deployment
✓ Cost-effective operations

**Next Steps**:
1. Set up development environment
2. Create detailed technical specifications
3. Begin Sprint 1 development
4. Establish DevOps pipeline
5. Prepare for beta testing

---

**Document Version**: 1.0  
**Last Updated**: April 9, 2026  
**Next Review**: End of Sprint 2

