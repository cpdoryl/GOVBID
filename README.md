# GovBid: AI-Powered Government Procurement Platform

**Version**: 2.0 (Universal Platform)  
**Status**: Phase 1 Development (Months 1-3)  
**Last Updated**: April 9, 2026

---

## Quick Links

- 📊 [Product Strategy](docs/govbid-pdr/PDR_GOVBID_UNIVERSAL.md) — Market analysis, features, revenue model
- 🛠️ [Technical Blueprint](docs/govbid-pdr/TECHNICAL_SPEC_GOVBID.md) — Architecture, APIs, database schema
- 🚀 [Quick Start Guide](docs/govbid-pdr/GOVBID_QUICK_START.md) — Implementation plan, phases, budget
- 📱 [Workflows & UX](docs/govbid-pdr/WORKFLOW_DIAGRAMS.md) — User journeys, data flows
- 📍 [Master Index](docs/govbid-pdr/GOVBID_MASTER_INDEX.md) — Navigation & reference

---

## What is GovBid?

**GovBid** is a B2B SaaS platform that empowers **50,000+ Indian vendors** to automatically:
- Discover relevant government tenders across portals (GeM, UPNISHAD, e-Tendering, NPROCURE)
- Evaluate bid feasibility against their capabilities
- Generate professional bids in **2-3 hours** (vs. 2-5 days manual)
- Win **2-2.5x more contracts** with data-driven pricing

---

## Market Opportunity

| Metric | Value |
|--------|-------|
| **TAM** | ₹500+ crores |
| **Target Vendors** | 50,000+ |
| **Year 1 Target** | 5,000-8,000 subscriptions |
| **Year 1 MRR** | ₹2.5-5 crores |
| **Break-even** | Month 15 |

---

## Technology Stack

### Frontend
- React.js 18+ with TypeScript (responsive web design for all devices)
- Tailwind CSS for styling
- Redux Toolkit for state management
- Mobile-optimized UI (no native mobile app)

### Backend
- FastAPI (Python 3.11+) for REST APIs
- Node.js + Socket.io for real-time features
- Celery + Redis for async jobs

### Database & Cache
- PostgreSQL 15+ (primary database)
- Redis 7+ (cache & sessions)
- Elasticsearch 8+ (search)
- Pinecone/Milvus (vector embeddings)

### AI/ML
- Claude API (Anthropic) for bid generation
- TensorFlow/PyTorch for custom models
- Category classification via ML

### Infrastructure
- AWS (ECS, RDS, S3, CloudFront)
- Terraform for IaC
- GitHub Actions for CI/CD

---

## Project Structure

```
govbid/
├── docs/
│   └── govbid-pdr/                 # Documentation (PDR, Technical Spec, etc.)
│       ├── PDR_GOVBID_UNIVERSAL.md
│       ├── TECHNICAL_SPEC_GOVBID.md
│       ├── GOVBID_QUICK_START.md
│       ├── WORKFLOW_DIAGRAMS.md
│       └── GOVBID_MASTER_INDEX.md
│
├── phase-1-setup/                  # Phase 1 planning & setup
│   ├── SPRINT_PLAN.md
│   ├── TEAM_STRUCTURE.md
│   └── WEEK_BY_WEEK_TASKS.md
│
├── project-config/                 # Configuration files
│   ├── .env.example
│   └── docker-compose.yml
│
├── src/
│   ├── backend/                    # Python/FastAPI backend
│   ├── frontend/                   # React web app
│   └── mobile/                     # React Native mobile app
│
├── database/                       # Database scripts
│   └── schema.sql
│
├── devops/                         # DevOps & deployment
│   └── Dockerfile
│
├── design/                         # Design system
│   └── design-system.md
│
└── CLAUDE.md                       # Project context
```

---

## Phase 1: MVP (Months 1-3)

### Goal
Launch with 50-100 paid subscriptions and ₹30-50 lakh MRR

### Key Features
1. Vendor signup & profile management
2. Manual tender input
3. Category selection (50+ UNSPSC)
4. Auto-matching
5. BOQ generation
6. PDF bid generation
7. Basic analytics
8. Subscription management

---

## Getting Started

### Prerequisites
- Node.js 18+
- Python 3.11+
- PostgreSQL 15+
- Docker

### Documentation

Start with these in order:
1. **Read**: [Master Index](docs/govbid-pdr/GOVBID_MASTER_INDEX.md) (20 min)
2. **Understand**: [Quick Start](docs/govbid-pdr/GOVBID_QUICK_START.md) (30 min)
3. **Plan**: [PDR Strategy](docs/govbid-pdr/PDR_GOVBID_UNIVERSAL.md) (45 min)
4. **Build**: [Technical Spec](docs/govbid-pdr/TECHNICAL_SPEC_GOVBID.md) (60 min)

---

## Team Structure (Phase 1)

- Product Lead
- Tech Lead
- Backend Engineer
- Frontend Engineer
- QA Engineer
- Designer
- Project Manager

---

## Key Milestones

| Milestone | Target | Criteria |
|-----------|--------|----------|
| **Setup** | Week 2 | Environment ready |
| **Auth** | Week 4 | Signup/login live |
| **Features** | Week 8 | All core features |
| **Beta** | Week 10 | 50+ signups |
| **Launch** | Week 12 | 100+ paid customers |

---

## Year 1 Financials

```
Investment:    ₹2.91 crores
Revenue:       ₹60-80 lakhs
Break-even:    Month 15
```

---

## Next Steps

1. **Today**: Read README + Master Index
2. **This Week**: Schedule kickoff, review PDR
3. **Week 2**: Setup environment, create sprint plan
4. **Week 3**: Begin Phase 1 development

---

**Status**: Ready for Phase 1  
**Last Updated**: April 9, 2026

