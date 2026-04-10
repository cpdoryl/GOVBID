# PRODUCT DEVELOPMENT REVIEW (PDR)
## TenderBot: AI-Powered Tender Management & Bidding Platform

**Version**: 1.0  
**Date**: April 9, 2026  
**Status**: Detailed Design Phase  
**Product Owner**: Vijaya Electrical EPC Contractors  
**Target Market**: Indian Electrical Contractors (All Grades)

---

## EXECUTIVE SUMMARY

**TenderBot** is a B2B SaaS platform that empowers electrical contractors to:
- Automatically identify relevant tenders across government portals
- Evaluate bid feasibility against company capabilities
- Generate optimized bid documents
- Track tender responses and win/loss analysis
- Improve tender success rate and operational efficiency

**Business Model**: Subscription-based with tiered pricing based on company turnover and feature access.

---

## 1. PRODUCT VISION & OBJECTIVES

### 1.1 Vision Statement
*"Democratize tender bidding for Indian electrical contractors by providing an AI-powered platform that automates tender identification, feasibility evaluation, and bid optimization."*

### 1.2 Key Objectives
1. **Reduce Tender Processing Time**: 80% reduction (from 3-5 days to 12-24 hours)
2. **Improve Bid Success Rate**: Target 35-40% win rate (industry average: 15-20%)
3. **Scale to 10,000+ Contractors**: From single-company tool to multi-tenant platform
4. **Enable Data-Driven Bidding**: Eliminate guesswork with capability matching & pricing intelligence
5. **Generate Recurring Revenue**: SaaS model with predictable MRR

### 1.3 Success Metrics (KPIs)
| Metric | Target | Timeline |
|--------|--------|----------|
| Active Subscribers | 500+ | Year 1 |
| Monthly Recurring Revenue (MRR) | ₹25-30 lakhs | Year 1 |
| Average Win Rate Improvement | +15-20% | Per contractor |
| Platform Uptime | 99.9% | Ongoing |
| Customer Churn Rate | <5% | Monthly |
| Avg. Tender Processing Time | <2 hours | Per submission |

---

## 2. MARKET & COMPETITIVE ANALYSIS

### 2.1 Target Addressable Market (TAM)
- **India**: ~12,000 registered electrical contractors (License Grade: Super, Grade-1, Grade-2)
- **Geographic Focus**: Phase 1: Karnataka; Phase 2: South India; Phase 3: Pan-India
- **Initial TAM**: 500-800 contractors (Super Grade + Grade-1 in high-bid-activity zones)

### 2.2 Competitor Landscape
| Competitor | Type | Weakness | Opportunity |
|------------|------|----------|-------------|
| Manual Email Alerts | Manual | Time-consuming, error-prone | Automation |
| Generic Tender Portals (GeM, eBid) | Portal | No intelligence, no AI | AI-powered filtering |
| In-house ERP tools | Legacy | Expensive, complex, tender-unaware | Specialized SaaS |
| **TenderBot (Us)** | **SaaS + AI** | **None yet** | **Integrated end-to-end solution** |

### 2.3 Competitive Advantages
1. **AI-Powered Matching**: Capability + pricing + norms evaluation in real-time
2. **Multi-Portal Integration**: GeM, KPTCL, state portals, national tenders (single dashboard)
3. **Auto-Bid Generation**: Tender → BOQ → Cost Estimate → Bid Document (2 hours vs. 2 days)
4. **Company-Specific Training**: Learns contractor's past projects, success patterns, pricing strategy
5. **Compliant by Design**: Built for IS Standards, KVPP, Indian government procurement norms

---

## 3. PRODUCT ARCHITECTURE

### 3.1 System Architecture (High-Level)
```
┌─────────────────────────────────────────────────────────────────┐
│                        TenderBot Platform                        │
├──────────────┬──────────────┬──────────────┬──────────────────────┤
│              │              │              │                      │
│   WEB APP    │  MOBILE APP  │  API LAYER   │  ADMIN DASHBOARD     │
│              │              │              │                      │
└──────┬───────┴──────┬───────┴──────┬───────┴──────────┬───────────┘
       │              │              │                  │
       └──────────────┴──────────────┴──────────────────┘
                      │
            ┌─────────┴─────────┐
            │                   │
    ┌───────▼────────┐    ┌────▼──────────┐
    │  CORE SERVICES │    │  DATA LAYER   │
    ├────────────────┤    ├───────────────┤
    │ • Tender Fetch │    │ • PostgreSQL  │
    │ • AI Matcher   │    │ • Redis Cache │
    │ • Bid Engine   │    │ • S3 Storage  │
    │ • Analytics    │    │ • Vector DB   │
    └─────┬──────────┘    └────┬──────────┘
          │                    │
    ┌─────┴────────────────────┴─────┐
    │   EXTERNAL INTEGRATIONS        │
    ├────────────────────────────────┤
    │ • GeM API / Portal Scraper     │
    │ • KPTCL Website Parser         │
    │ • Email/SMS Notifications      │
    │ • Payment Gateway (Razorpay)   │
    │ • GST / Document Verification  │
    └────────────────────────────────┘
```

### 3.2 Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Frontend** | React.js + TypeScript | Fast, scalable, component-based |
| **Backend** | Python (FastAPI) + Node.js | AI integration (Python), real-time (Node) |
| **AI/ML** | Claude API + Custom Models | Tender matching, bid generation, risk assessment |
| **Database** | PostgreSQL (relational) | Multi-tenant data isolation, ACID compliance |
| **Cache** | Redis | Session management, real-time tender feed |
| **Storage** | AWS S3 | Document uploads, generated PDFs, backups |
| **Vector DB** | Pinecone / Milvus | Semantic search across tender history |
| **Hosting** | AWS (EC2 + RDS + Lambda) | Scalability, compliance, disaster recovery |
| **Authentication** | Auth0 / AWS Cognito | Secure multi-tenant auth |

---

## 4. PRODUCT FEATURES & MODULES

### 4.1 Core Modules

#### **Module 1: Company Onboarding & Profile Management**
**Purpose**: Enable contractors to register and configure their company profile

| Feature | Description | Priority |
|---------|-------------|----------|
| **Registration** | Email/GST-based signup with email verification | P0 |
| **Company Profile** | License grade, turnover, kV specialization, past projects | P0 |
| **Document Upload** | GST cert, license, past BOQs, cost estimates, project photos | P0 |
| **Team Management** | Add team members with role-based access (Admin, Bid Manager, Viewer) | P1 |
| **Capability Matrix** | Define what kV levels, equipment, project types the company can bid on | P0 |
| **Pricing Strategy** | Setup standard markup %, profit margin rules, cost-plus method | P0 |

#### **Module 2: Tender Discovery & Monitoring**
**Purpose**: Automatically identify and track relevant tenders

| Feature | Description | Priority |
|---------|-------------|----------|
| **Multi-Portal Integration** | Fetch tenders from GeM, KPTCL, state portals, DK POWER, etc. | P0 |
| **Smart Filters** | Voltage level (110kV, 66kV, 33kV), equipment type, location, value range | P0 |
| **Real-Time Alerts** | Instant notification when matching tender is published | P0 |
| **Tender Dashboard** | Sortable view: Active, Bid Due Soon, Archived | P1 |
| **Tender Details Parser** | Auto-extract key info: scope, specifications, timeline, eligibility | P0 |
| **Compliance Checker** | Auto-verify if company meets PQ criteria | P0 |

#### **Module 3: Feasibility & Capability Matching**
**Purpose**: AI-powered evaluation of bid-worthiness

| Feature | Description | Priority |
|---------|-------------|----------|
| **Capability Matcher** | Match tender specs against company capability matrix (90%+ automation) | P0 |
| **Risk Scorer** | Identify yellow/red flags: new scope, tight timeline, unfamiliar region | P0 |
| **Competitor Analysis** | Historical win/loss data (aggregated, anonymized) | P2 |
| **Financing Check** | Estimate working capital required; flag if company capacity stretched | P1 |
| **Norms Validator** | Cross-check against IS Standards, KVPP, safety requirements | P1 |

#### **Module 4: Intelligent Bid Generation**
**Purpose**: Auto-create compliant, optimized bid documents

| Feature | Description | Priority |
|---------|-------------|----------|
| **BOQ Mapping** | Tender specs → Pull matching items from master_prices.csv + company rates | P0 |
| **Cost Estimation** | Auto-calculate: Material + Labor + Contingency + GST + Profit Margin | P0 |
| **Method Statement** | Auto-generate execution plan, timeline, mobilization strategy | P1 |
| **Compliance Docs** | Auto-fill: Methodology, QA Plan, Safety Plan, Experience Certificates | P1 |
| **Version Control** | Maintain bid versions, allow A/B testing, track changes | P1 |
| **PDF Generation** | Export professional, submission-ready bid document | P0 |

#### **Module 5: Analytics & Insights**
**Purpose**: Help contractors improve bidding strategy over time

| Feature | Description | Priority |
|---------|-------------|----------|
| **Win/Loss Analysis** | Track which tenders won/lost, identify success patterns | P1 |
| **Bid Success Dashboard** | Win rate %, avg margin, projects by region/type | P1 |
| **Pricing Intelligence** | Benchmark own pricing against market data (aggregated) | P2 |
| **Competitor Insights** | Anonymized win/loss trends by region, contractor size | P2 |
| **Capacity Utilization** | Identify resource bottlenecks, project pipeline visibility | P1 |

#### **Module 6: Team Collaboration & Approvals**
**Purpose**: Multi-user workflows for bid creation and approval

| Feature | Description | Priority |
|---------|-------------|----------|
| **Bid Approval Workflow** | Draft → Review → Approve → Submit flow with notifications | P1 |
| **Comments & Feedback** | In-bid commenting on specs, cost estimates, risk flags | P1 |
| **Audit Trail** | Log all edits, approvals, submissions for compliance | P1 |
| **Role-Based Access** | Admin, Bid Manager, Finance Lead, Project Head (custom permissions) | P0 |

#### **Module 7: Document Management**
**Purpose**: Centralized repository for company & project documents

| Feature | Description | Priority |
|---------|-------------|----------|
| **Document Upload** | Drag-drop for certificates, past BOQs, photos, technical docs | P0 |
| **Auto-Tagging** | AI categorizes documents: License, Certificate, Project Photo, etc. | P1 |
| **Version History** | Track document updates, compliance date tracking | P1 |
| **Expiry Alerts** | Notify before certificate/license expiry | P2 |

#### **Module 8: Submission & Tracking**
**Purpose**: Manage tender submissions and track responses

| Feature | Description | Priority |
|---------|-------------|----------|
| **Pre-Submission Checklist** | Verify all docs present, no compliance gaps before submit | P0 |
| **Tender Submission** | Auto-package & submit to tender portal (manual + guided) | P1 |
| **Response Tracking** | Log tender outcomes: Selected, Rejected, Re-tendered, Won | P1 |
| **Timeline Management** | Tender calendar with key dates: Publication, Bid Closure, Result | P0 |

---

## 5. USER ROLES & WORKFLOWS

### 5.1 User Personas

#### **Persona 1: Company Admin (Owner / Director)**
- **Responsibilities**: Oversee all bidding, approve major bids, manage team
- **Features Used**: Dashboard, Analytics, Team Management, Approval Workflow
- **Time Spent**: 1-2 hours/week

#### **Persona 2: Bid Manager**
- **Responsibilities**: Create bids, modify costs, communicate with PM, prepare submissions
- **Features Used**: Tender Discovery, Bid Generation, Collaboration, Submission
- **Time Spent**: 20-30 hours/week (peak during tender season)

#### **Persona 3: Finance Lead**
- **Responsibilities**: Verify pricing, ensure margin compliance, budget checks
- **Features Used**: Cost Estimation, Pricing Strategy, Approval Workflow, Analytics
- **Time Spent**: 5-10 hours/week

#### **Persona 4: Project Manager / Technical Lead**
- **Responsibilities**: Validate technical specs, confirm feasibility, provide input on timelines
- **Features Used**: Capability Matrix, Feasibility Assessment, Comments, Approval
- **Time Spent**: 5-8 hours/week (on active bids)

### 5.2 User Journey Map

```
╔════════════════════════════════════════════════════════════════════════════╗
║                    USER JOURNEY: COMPANY ONBOARDING                        ║
╠════════════════════════════════════════════════════════════════════════════╣
║                                                                            ║
║  STEP 1: SIGNUP        STEP 2: PROFILE        STEP 3: TRAINING        ║
║  ────────────────      ────────────────────   ────────────────────    ║
║  • Email signup         • Enter company name   • Upload past projects   ║
║  • GST verification     • License grade         • Set pricing rules      ║
║  • Password setup       • Turnover             • Define capabilities    ║
║  • Email verify         • HQ location          • First tender demo       ║
║  Time: 5 min            Time: 15 min           Time: 20 min             ║
║                                                                         ║
║  ✓ Account Active → Ready for Tender Discovery                        ║
║                                                                         ║
╚════════════════════════════════════════════════════════════════════════════╝
```

```
╔════════════════════════════════════════════════════════════════════════════╗
║              WORKFLOW: TENDER IDENTIFICATION TO SUBMISSION                 ║
╠════════════════════════════════════════════════════════════════════════════╣
║                                                                            ║
║  [Tender Published on GeM/KPTCL]                                          ║
║          ↓                                                                 ║
║  [TenderBot Scrapes & Analyzes]                                           ║
║          ↓                                                                 ║
║  [AI Matcher: Does it fit company profile?]                               ║
║       YES ↙         ↘ NO                                                 ║
║          ↓           ↓                                                   ║
║   [Alert Sent]   [Filtered Out]                                          ║
║        ↓                                                                   ║
║   [Bid Manager Views Tender]                                              ║
║        ↓                                                                   ║
║   [1-Click: "Start Bid"]                                                  ║
║        ↓                                                                   ║
║   [System Auto-Fills: BOQ, Cost Est., Compliance Docs]                    ║
║        ↓                                                                   ║
║   [Bid Manager Reviews & Adjusts (10-30 min)]                             ║
║        ↓                                                                   ║
║   [Route for Approvals: PM → Finance → Admin]                             ║
║        ↓                                                                   ║
║   [All Approve?] ──YES→ [Generate PDF & Submit]                           ║
║        NO ↓                    ↓                                          ║
║        [Revise] ───────→  [Log in System + Send Confirmation]             ║
║                                ↓                                          ║
║                       [Track Response & Outcome]                          ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
```

---

## 6. SUBSCRIPTION MODEL & PRICING

### 6.1 Pricing Tiers

| Tier | Monthly Price | Annual Discount | Target | Features |
|------|---------------|-----------------|--------|----------|
| **Starter** | ₹4,999 | ₹49,990 (17% off) | Grade-2, Grade-3 | 5 tender submissions/mo, basic analytics, 1 user |
| **Professional** | ₹9,999 | ₹99,990 (17% off) | Grade-1 | 25 submissions/mo, full analytics, 5 users, auto BOQ |
| **Enterprise** | ₹19,999 | ₹199,990 (17% off) | Super Grade | Unlimited submissions, advanced AI, 20 users, API access, custom training |
| **White-Label** | Custom | Custom | Consortiums, Groups | Branded portal, 50+ users, dedicated support |

### 6.2 Revenue Model

**Monthly Recurring Revenue (MRR) Forecast**:
- **Year 1**: ₹25-30 lakhs (200-300 active subscribers)
- **Year 2**: ₹1-1.5 crores (1,000+ subscribers)
- **Year 3**: ₹3-5 crores (2,500+ subscribers)

**Additional Revenue Streams** (Future):
1. **Commission on Won Bids**: 0.5-1% of bid value (opt-in)
2. **Premium Datasets**: Historical tender pricing, competitor win rates
3. **API Licensing**: Allow contractors to integrate TenderBot into their ERP
4. **Professional Services**: Bid consulting, capability assessment

---

## 7. DATA REQUIREMENTS & SETUP

### 7.1 Company Onboarding Data (Required at Signup)

```
Company Profile:
├── Basic Info
│   ├── Company Name, GST Number, License Grade
│   ├── Incorporation Date, Turnover (Last 3 years)
│   ├── HQ Location, Branch Offices
│   └── Primary Contact (Name, Email, Phone)
│
├── Technical Capacity
│   ├── Voltage Levels: [110kV, 66kV, 33kV, 11kV, Others]
│   ├── Equipment Types: [Transformers, CBs, Switchgear, Reactors, Capacitors, Relays]
│   ├── Specialization: [Power, Distribution, Renewable, Industrial]
│   └── Resource Availability: [Max concurrent projects, avg team size]
│
├── Financial Profile
│   ├── Working Capital (₹ range)
│   ├── Bank Details (for bid bond, performance guarantee)
│   ├── Standard Markup % (e.g., 8-12%)
│   └── Credit Limit (max bid value per project)
│
├── Past Projects (Top 10-20)
│   ├── Project Name, Client, Value, Completion Date
│   ├── Voltage/MVA Rating, Scope
│   └── Project Photos & Certificates
│
└── Document Repository
    ├── GST Certificate
    ├── License (Super/Grade-1/2/3)
    ├── ISO Certifications (if any)
    ├── Insurance Certificates
    ├── Past BOQs & Cost Estimates (templates)
    └── Team Bios & Certifications
```

### 7.2 Master Data (Platform-Maintained)

```
Master_Prices.csv:
├── Item Category (Transformer, CB, Insulator, etc.)
├── Specification (110kV, 3-Phase, Oil-Immersed, etc.)
├── Unit (Each, Set, Pair)
├── Standard Market Rate (₹)
├── Lead Time (days)
└── Supplier List (optional)

Norms_Rules.csv:
├── Rule Type (IS Standards, KVPP, Safety)
├── Applicable To (All, State-specific, Grade-specific)
├── Validation Logic (checklist)
└── Non-Compliance Impact

Tender_History.db:
├── Past Tenders (last 2 years)
├── Bidder Count, Win/Loss Outcomes
├── Winning Bid Value (if available)
└── Anonymized Historical Data
```

---

## 8. SECURITY & COMPLIANCE

### 8.1 Data Security
- **Encryption**: AES-256 for data at rest, TLS 1.3 for transit
- **Multi-Tenant Isolation**: Row-level security, separate databases per organization
- **Access Control**: OAuth 2.0 + JWT tokens, IP whitelisting for enterprise
- **Audit Logs**: All user actions logged with timestamps, IP, change details

### 8.2 Compliance Requirements
- **GST Compliance**: Valid GST verification before signup
- **License Verification**: Cross-check with SEBI/state regulatory databases (Phase 2)
- **Data Privacy**: GDPR-aligned (though primary market is India)
- **Government Procurement Standards**: IS 1361, KVPP, NRLM compliance
- **Document Standards**: Submitted bids must conform to tender portal specifications

---

## 9. IMPLEMENTATION ROADMAP

### Phase 1: MVP (Months 1-3)
**Goal**: Launch with core functionality, acquire first 50-100 contractors

**Deliverables**:
- ✓ Company signup & profile management
- ✓ Manual tender input (UI for contractors to paste tender details)
- ✓ Capability matching (basic rules engine)
- ✓ BOQ auto-fill (from master_prices.csv)
- ✓ PDF bid generation
- ✓ Team management (basic)
- ✓ Mobile-responsive web app

**Resources**: 2 Backend (Python/Node), 2 Frontend (React), 1 QA

---

### Phase 2: Growth (Months 4-6)
**Goal**: Scale to 300-500 subscribers, integrate tender portals

**Deliverables**:
- ✓ GeM API integration (auto-fetch tenders)
- ✓ Real-time alerts (email, SMS, in-app)
- ✓ Advanced analytics dashboard
- ✓ Approval workflow (multi-user)
- ✓ Document repository with auto-tagging
- ✓ Mobile app (iOS + Android)

**Resources**: +1 Backend (scraping/APIs), +1 Frontend, +1 Data Engineer

---

### Phase 3: Intelligence (Months 7-9)
**Goal**: AI-powered features, 800+ subscribers

**Deliverables**:
- ✓ Claude API integration for bid generation
- ✓ Compliance auto-checking (norms validator)
- ✓ Competitor analysis (win/loss patterns)
- ✓ Pricing intelligence (benchmarking)
- ✓ Risk scoring
- ✓ Proposal quality enhancement

**Resources**: +1 ML Engineer, +1 AI Specialist (Claude)

---

### Phase 4: Maturity (Months 10-12)
**Goal**: 1,500+ subscribers, profitability

**Deliverables**:
- ✓ White-label version (for consortiums)
- ✓ API for contractor ERP integration
- ✓ Advanced reporting & dashboards
- ✓ KPTCL, state portals integration
- ✓ Commission-based bid sharing (optional)
- ✓ 24/7 customer support

**Resources**: Full team + support team

---

## 10. GO-TO-MARKET (GTM) STRATEGY

### 10.1 Awareness (Months 1-2)
1. **LinkedIn Campaign**: Target Grade-1, Super Grade contractors with case studies
2. **Industry Events**: NASSCOM, IEEE, power sector conferences
3. **Email Outreach**: Direct to company emails (via LinkedIn Sales Navigator)
4. **Free Webinar**: "How to Win 40% More Tenders in 2026" (lead magnet)
5. **PR Placement**: "Local AI Startup Helps Contractors Win ₹50cr+ in Tenders"

### 10.2 Acquisition (Months 3-6)
1. **Free Trial**: 14-day free trial for new signups (5 tender submissions)
2. **Referral Program**: Existing user gets ₹1,000 credit per referred customer (pays for 2 months)
3. **Partnership with Industry Bodies**: FICCII, IEEMA endorsement
4. **Enterprise Sales**: Direct outreach to top 50 contractors in each state

### 10.3 Retention (Ongoing)
1. **Onboarding Program**: Personal setup call for new customers
2. **Monthly Webinars**: Tips on tender winning, new features, case studies
3. **Customer Success Manager**: For Enterprise tier
4. **NPS Tracking**: Target >50 NPS (Net Promoter Score)

---

## 11. COMPETITIVE POSITIONING & MESSAGING

### 11.1 Value Proposition
"**TenderBot**: Turn Government Tenders into Guaranteed Revenue. Let AI handle the complexity."

### 11.2 Key Messages
1. **Speed**: From 3 days to 3 hours—submit more bids, win more projects
2. **Accuracy**: AI-powered compliance ensures zero rejections due to missing docs
3. **Intelligence**: Benchmarked pricing strategy + competitor insights = higher margins
4. **Scale**: Manage 10x more tenders with same team
5. **Risk-Free**: Only pay if it helps—try free for 14 days

### 11.3 Positioning vs. Competitors
- **vs. Manual Process**: 10x faster, zero errors
- **vs. Generic Portals**: Specialized for contractors, AI-powered
- **vs. Expensive ERP**: Affordable, tender-focused, no implementation hassle

---

## 12. FINANCIAL PROJECTIONS

### 12.1 Investment Required
| Category | Cost | Notes |
|----------|------|-------|
| **Product Development** | ₹15-20 lakhs | 3-4 months, 6 engineers |
| **Infrastructure (AWS, tools)** | ₹2 lakhs/month | Scales with users |
| **Marketing & Sales** | ₹5-8 lakhs | LinkedIn ads, events, sales hires |
| **Operations (support, legal)** | ₹3-5 lakhs | Compliance, customer support |
| **Total Year 1** | **₹40-50 lakhs** | Break-even by Q4 |

### 12.2 Revenue Projections

**Conservative Scenario** (200 paid subscribers):
- MRR: ₹25 lakhs
- ARR: ₹3 crores
- Gross Margin: 75%
- Operating Margin: -20% (investing in growth)

**Optimistic Scenario** (500 paid subscribers):
- MRR: ₹60 lakhs
- ARR: ₹7.2 crores
- Gross Margin: 75%
- Operating Margin: +15% (profitable)

### 12.3 Payback Period
- **Break-even**: Month 8-10 of operations
- **Payback Period**: 12-18 months (on initial investment)
- **3-Year Revenue**: ₹15-20 crores (if 1,500+ subscribers)

---

## 13. RISK ANALYSIS & MITIGATION

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|-----------|
| **Tender portal APIs change/block scraping** | High | Medium | Build relationships with portal teams, maintain manual upload option |
| **Low initial adoption** | High | Medium | Strong GTM, free trial, referral program, industry partnerships |
| **Competition from established players** | Medium | Low | First-mover advantage, specialized feature set, superior UX |
| **Data security breach** | Critical | Low | SOC 2 compliance, regular security audits, cyber insurance |
| **Regulatory changes (GST, procurement laws)** | Medium | Low | Maintain compliance team, modular rules engine, quarterly updates |
| **High customer acquisition cost** | Medium | Medium | Viral loop (referrals), community building, word-of-mouth |

---

## 14. SUCCESS CRITERIA & MILESTONES

| Milestone | Target Date | Success Metric |
|-----------|-------------|----------------|
| **MVP Launch** | Month 3 | 50+ signups, 10+ active subscriptions |
| **Growth Phase** | Month 6 | 300+ signups, 80+ paid subscribers, ₹8 lakh MRR |
| **Intelligence Layer** | Month 9 | 800+ signups, 200+ paid subscribers, ₹15 lakh MRR |
| **Maturity** | Month 12 | 1,500+ signups, 350+ paid subscribers, ₹25 lakh MRR, break-even |

---

## 15. APPENDICES

### Appendix A: Detailed Feature Specifications
*[To be expanded in Phase 2 - Technical Design Document]*

### Appendix B: User Interface Mockups
*[To be created with Figma - See separate design file]*

### Appendix C: API Specifications
*[To be defined in API Design Document]*

### Appendix D: Tender Portal Integration Map
```
┌─────────────────────────────────────────────┐
│       Tender Portal Integration Map         │
├─────────────────────────────────────────────┤
│ 1. GeM (Government e-Marketplace)           │
│    - API: Available (restricted access)     │
│    - Strategy: Partner or scrape            │
│                                             │
│ 2. KPTCL (Karnataka Power Trans.)           │
│    - API: Not available                     │
│    - Strategy: Web scraping + manual        │
│                                             │
│ 3. State Tenders (TN, AP, MH, etc.)        │
│    - API: Varies by state                   │
│    - Strategy: Custom scrapers              │
│                                             │
│ 4. National Portals (NPROCURE, etc.)       │
│    - API: Some availability                 │
│    - Strategy: API + fallback scrape        │
│                                             │
│ 5. Specialized (DRDO, BHEL, etc.)          │
│    - API: Limited                           │
│    - Strategy: Email alert signup + manual  │
└─────────────────────────────────────────────┘
```

### Appendix E: Customer Onboarding Checklist
```
Day 1 (Signup):
  ☐ Email verification
  ☐ Password setup
  ☐ Basic company info

Day 2-3 (Profile Setup):
  ☐ License & GST upload
  ☐ Turnover entry
  ☐ Capability matrix definition
  ☐ Pricing rules setup

Day 4-5 (Training):
  ☐ Past projects upload
  ☐ First tender demo walkthrough
  ☐ Team member invitation
  ☐ Document template setup

Day 6 (Go-Live):
  ☐ First tender sourced from platform
  ☐ First bid generated
  ☐ Training call completed
  ☐ Feedback captured
```

---

## 16. GLOSSARY

| Term | Definition |
|------|-----------|
| **BOQ** | Bill of Quantities (itemized list of materials & services) |
| **PQ** | Pre-Qualification (contractor eligibility assessment) |
| **MVA** | Megavolt Ampere (transformer rating) |
| **KVPP** | Karnataka Vaidyutikrana Gram Panchayat Policy |
| **IS** | Indian Standard (national technical standards) |
| **MRR** | Monthly Recurring Revenue |
| **SaaS** | Software as a Service |
| **Multi-Tenant** | One platform serving multiple independent customers |
| **API** | Application Programming Interface |
| **NPS** | Net Promoter Score (customer satisfaction metric) |

---

## 17. APPROVAL & SIGN-OFF

| Role | Name | Signature | Date |
|------|------|-----------|------|
| **Product Owner** | [Company Director] | _________________ | ________ |
| **Technical Lead** | [CTO/Lead Dev] | _________________ | ________ |
| **Business Lead** | [Sales/Growth] | _________________ | ________ |

---

**Document Version**: 1.0  
**Last Updated**: April 9, 2026  
**Next Review**: After MVP launch (Month 3)

