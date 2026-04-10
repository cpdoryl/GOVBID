# Phase 1 Sprint Plan: MVP Development (Weeks 1-12)

**Timeline**: 12 weeks  
**Team Size**: 7 people  
**Goal**: Launch MVP with 50-100 paid subscriptions, ₹30-50 lakh MRR

---

## Sprint Overview

```
SPRINT 1-2 (Weeks 1-2): FOUNDATION
├─ Project setup, environments, tech stack
├─ Database design & schema
└─ API boilerplate & authentication

SPRINT 3-4 (Weeks 3-4): CORE FEATURES
├─ Vendor signup & profile management
├─ Category system (50+ UNSPSC)
├─ Tender input (manual)
└─ Basic database queries

SPRINT 5-6 (Weeks 5-6): INTELLIGENCE
├─ Auto-matching (vendor → tender)
├─ BOQ generation (from catalog)
├─ Cost estimation
└─ Bid document creation

SPRINT 7-8 (Weeks 7-8): WORKFLOWS
├─ Approval workflow (multi-user)
├─ PDF generation
├─ Analytics dashboard
└─ Submission tracking

SPRINT 9-10 (Weeks 9-10): POLISH
├─ Mobile responsiveness
├─ Performance optimization
├─ Testing & bug fixes
└─ Design system

SPRINT 11-12 (Weeks 11-12): LAUNCH
├─ UAT with beta customers
├─ Final bug fixes
├─ Deployment to production
└─ Customer onboarding
```

---

## SPRINT 1-2: FOUNDATION (Weeks 1-2)

### Week 1: Project Initialization

**Team**: All  
**Daily Standup**: 9:30 AM (15 min)

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| GitHub repos setup (frontend, backend) | Tech Lead | 0.5 | - |
| Docker & Docker Compose configuration | Tech Lead | 1 | - |
| AWS account setup & VPC configuration | Tech Lead | 1 | - |
| PostgreSQL local setup + testing | Backend | 0.5 | - |
| Figma workspace + design system kickoff | Designer | 1 | - |
| FastAPI boilerplate project creation | Backend | 1 | - |
| React project creation & package setup | Frontend | 0.5 | - |
| Project communication setup (Slack, Jira) | PM | 0.5 | - |
| Team onboarding & documentation review | PM | 1 | - |
| Tech stack validation & tool installation | All | 1 | - |

**Deliverables**:
- ✓ GitHub repos with Git flow
- ✓ All environments configured (Local, Dev, Staging, Prod plans)
- ✓ Docker setup working
- ✓ Team communication infrastructure ready

---

### Week 2: Architecture & Database

**Focus**: Database design, API architecture, initial backend code

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Database schema design review | Tech Lead, Backend | 2 | - |
| PostgreSQL schema creation (13 tables) | Backend | 2 | - |
| FastAPI app structure (folders, config) | Backend | 1 | - |
| Auth0/Cognito integration planning | Tech Lead | 1 | - |
| API endpoint list creation & docs | Backend | 1 | - |
| Frontend folder structure & component library plan | Frontend | 1 | - |
| Redux store setup & slices | Frontend | 1 | - |
| Database seed data (categories, rates) | Backend | 1 | - |

**Deliverables**:
- ✓ Complete database schema in PostgreSQL
- ✓ API blueprint (35+ endpoints documented)
- ✓ FastAPI project structure ready
- ✓ React component structure ready
- ✓ Category master data (50+ UNSPSC codes)

---

## SPRINT 3-4: CORE FEATURES (Weeks 3-4)

### Week 3: Authentication & Vendor Profile

**Focus**: User registration, authentication, company profile management

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| JWT authentication setup (FastAPI) | Backend | 1.5 | - |
| Vendor signup API endpoint | Backend | 1 | - |
| Email verification flow | Backend | 1 | - |
| Login & logout endpoints | Backend | 1 | - |
| Vendor profile API (GET/PUT) | Backend | 1 | - |
| Category selection UI component | Frontend | 1 | - |
| Vendor profile form (React) | Frontend | 1.5 | - |
| Profile image upload to S3 | Backend | 1 | - |
| Auth Redux slices & middleware | Frontend | 1.5 | - |
| QA test cases for auth flow | QA | 1 | - |

**Deliverables**:
- ✓ User signup/login/logout working
- ✓ Vendor profile management functional
- ✓ Email verification tested
- ✓ Category selection UI

---

### Week 4: Tender Input & Database

**Focus**: Manual tender input, tender storage, basic queries

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Tender input form design | Designer | 1 | - |
| Tender creation API endpoint | Backend | 1.5 | - |
| Tender list API (with pagination) | Backend | 1 | - |
| Tender detail API | Backend | 0.5 | - |
| Tender input form (React) | Frontend | 1.5 | - |
| Tender list display | Frontend | 1 | - |
| Database indexing for queries | Backend | 1 | - |
| Search functionality (basic) | Backend, Frontend | 1 | - |
| Mobile responsiveness check | Frontend | 1 | - |
| Integration testing (auth → tender) | QA | 1 | - |

**Deliverables**:
- ✓ Tender input form functional
- ✓ Tender list & detail views
- ✓ Database queries optimized
- ✓ Mobile responsive

---

## SPRINT 5-6: INTELLIGENCE (Weeks 5-6)

### Week 5: Matching & BOQ Foundation

**Focus**: Capability matching, initial BOQ system

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Vendor capability matrix setup | Backend | 1 | - |
| Matching algorithm (basic rules) | Backend | 2 | - |
| Match score calculation | Backend | 1.5 | - |
| Matching API endpoint | Backend | 1 | - |
| BOQ master data (items by category) | Backend | 1.5 | - |
| BOQ generation logic (simple) | Backend | 1.5 | - |
| Match score display in UI | Frontend | 1 | - |
| Matching history tracking | Backend | 1 | - |
| QA testing of matching logic | QA | 1 | - |

**Deliverables**:
- ✓ Vendor matching working (90%+ accuracy)
- ✓ Match scores calculated per tender
- ✓ BOQ master data loaded
- ✓ BOQ generation logic ready

---

### Week 6: Cost Estimation & PDF

**Focus**: Pricing, cost estimation, PDF generation

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Pricing strategy per vendor | Backend | 1 | - |
| Cost estimation algorithm | Backend | 1.5 | - |
| GST calculation logic | Backend | 1 | - |
| BOQ table display (React) | Frontend | 1.5 | - |
| Cost estimator UI | Frontend | 1 | - |
| PDF generation library setup | Backend | 1 | - |
| Bid PDF template creation | Backend | 1.5 | - |
| PDF download endpoint | Backend | 1 | - |
| Cost validation & testing | QA | 1 | - |

**Deliverables**:
- ✓ Cost estimation working per vendor
- ✓ BOQ displayed in UI
- ✓ PDF generation functional
- ✓ PDF download tested

---

## SPRINT 7-8: WORKFLOWS (Weeks 7-8)

### Week 7: Approvals & Tracking

**Focus**: Multi-user workflow, bid approval, tracking

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Bid status workflow design | Product Lead | 0.5 | - |
| Team member management API | Backend | 1 | - |
| Approval status tracking | Backend | 1.5 | - |
| Approval notification system | Backend, Node | 1.5 | - |
| Approval UI component (React) | Frontend | 1.5 | - |
| Comments on bids (feature) | Backend, Frontend | 1.5 | - |
| Bid submission endpoint | Backend | 1 | - |
| Submission confirmation email | Backend | 1 | - |
| Workflow testing | QA | 1 | - |

**Deliverables**:
- ✓ Multi-user approval workflow functional
- ✓ Notifications sent on approvals
- ✓ Bid submission tracked
- ✓ Comments & collaboration enabled

---

### Week 8: Analytics Dashboard

**Focus**: Basic analytics, dashboards, reporting

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Analytics data collection setup | Backend | 1 | - |
| Bid summary API (count, value, etc.) | Backend | 1 | - |
| KPI calculations (win rate, margin, etc.) | Backend | 1.5 | - |
| Dashboard design | Designer | 1 | - |
| Dashboard UI component (React) | Frontend | 2 | - |
| Charts & visualizations (Chart.js) | Frontend | 1.5 | - |
| Export to CSV functionality | Backend, Frontend | 1 | - |
| Data aggregation queries | Backend | 1 | - |
| Dashboard testing | QA | 1 | - |

**Deliverables**:
- ✓ Basic analytics dashboard
- ✓ KPI calculations working
- ✓ Charts & visualizations
- ✓ Export functionality

---

## SPRINT 9-10: POLISH (Weeks 9-10)

### Week 9: Responsiveness & Performance

**Focus**: Mobile responsiveness, performance optimization, testing

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Mobile responsiveness audit (all pages) | Frontend | 1.5 | - |
| Tablet/mobile CSS optimization | Frontend | 1.5 | - |
| Touch interactions & mobile UX | Designer, Frontend | 1.5 | - |
| Backend performance optimization | Backend | 1.5 | - |
| Database query optimization | Backend | 1 | - |
| Frontend performance audit | Frontend | 1 | - |
| Caching strategy implementation | Backend, Frontend | 1 | - |
| Load testing (basic) | QA | 1 | - |

**Deliverables**:
- ✓ Fully responsive web design (mobile/tablet/desktop)
- ✓ Performance optimization done
- ✓ Database queries <100ms
- ✓ Load testing passed

---

### Week 10: Bug Fixes & Refinement

**Focus**: Testing, bug fixes, refinement, UAT prep

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Comprehensive testing (all features) | QA | 3 | - |
| Bug tracking & prioritization | QA, PM | 1 | - |
| Critical bug fixes | Backend, Frontend | 2 | - |
| UI/UX refinements | Designer, Frontend | 2 | - |
| Security review (basic) | Tech Lead | 1 | - |
| Documentation (API, features) | Tech Lead, Backend | 1 | - |
| Beta customer environment setup | DevOps | 1 | - |
| User onboarding flow test | PM, QA | 1 | - |

**Deliverables**:
- ✓ All critical bugs fixed
- ✓ Feature complete & tested
- ✓ Documentation ready
- ✓ Ready for beta launch

---

## SPRINT 11-12: LAUNCH (Weeks 11-12)

### Week 11: Beta Launch & Customer Testing

**Focus**: UAT with beta customers, final refinement

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Beta customer onboarding calls | PM | 1 | - |
| Gather user feedback | PM, Designer | 1.5 | - |
| Priority bug fixes (from feedback) | Backend, Frontend | 2 | - |
| Feature refinements (based on feedback) | Backend, Frontend | 1.5 | - |
| Payment system setup (Razorpay) | Backend | 1.5 | - |
| Subscription billing testing | Backend, QA | 1 | - |
| Email template creation | Marketing, Backend | 1 | - |
| Customer support documentation | PM | 1 | - |

**Deliverables**:
- ✓ 50+ beta signups
- ✓ Positive user feedback
- ✓ Bugs fixed based on feedback
- ✓ Payment system working

---

### Week 12: Production Launch

**Focus**: Final deployment, monitoring, customer acquisition

#### Tasks

| Task | Owner | Days | Status |
|------|-------|------|--------|
| Production deployment | DevOps | 1 | - |
| Monitoring & alerting setup (Datadog) | DevOps, Tech Lead | 1 | - |
| Final smoke testing | QA | 0.5 | - |
| DNS & domain configuration | DevOps | 0.5 | - |
| Launch announcement (email, LinkedIn) | Marketing, PM | 1 | - |
| Customer acquisition campaign | Sales, Marketing | 2 | - |
| Support onboarding (first 10 customers) | PM, Support | 2 | - |
| Success tracking & weekly review | PM | 1 | - |

**Deliverables**:
- ✓ Production live & stable
- ✓ 100+ paid subscriptions
- ✓ ₹30-50 lakh MRR achieved
- ✓ Customer support operational

---

## Roles & Responsibilities

### Product Lead
- Define features & priorities
- Customer interviews & feedback
- Sprint planning
- Stakeholder communication

### Tech Lead
- Architecture decisions
- Code quality & reviews
- DevOps & infrastructure
- Technical documentation

### Backend Engineer (1)
- APIs & database
- Authentication & security
- Integration with external APIs
- Performance optimization

### Frontend Engineer (1)
- React components & UI
- Redux state management
- Mobile responsiveness
- Frontend testing

### Designer
- UI/UX mockups (Figma)
- Design system & components
- Branding & visual identity
- User testing

### QA Engineer
- Test case creation
- Testing all features
- Bug tracking & reporting
- Performance testing

### Project Manager
- Sprint scheduling
- Team communication
- Progress tracking
- Stakeholder updates

---

## Communication & Meetings

### Daily
- **9:30 AM**: Team standup (15 min)
  - What did you do yesterday?
  - What will you do today?
  - Any blockers?

### Weekly
- **Monday 10:00 AM**: Sprint planning (60 min)
- **Friday 4:00 PM**: Sprint retrospective (45 min)
- **Wednesday 2:00 PM**: Tech sync (30 min)

### Bi-Weekly
- **Every other Monday 11:00 AM**: Stakeholder update (30 min)

---

## Success Criteria

### Phase 1 MVP Success
- ✓ All 8 core features built & tested
- ✓ 500+ vendor signups
- ✓ 50-100 paid subscriptions
- ✓ ₹30-50 lakh MRR
- ✓ <2 hour bid generation time
- ✓ 95%+ user satisfaction in beta
- ✓ Zero critical bugs in production

---

## Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| **Scope creep** | Strict feature list, weekly reviews |
| **Hiring delays** | Start recruiting immediately |
| **Database issues** | Load testing, performance optimization |
| **Integration delays** | Parallel development, mocking external APIs |
| **Customer feedback late** | Early beta with 5-10 customers by Week 10 |

---

## Notes

- Weeks are 5 working days (Mon-Fri)
- Each person works ~40 hours/week
- Buffer: 10% contingency per sprint
- Friday afternoons reserved for demos & retros
- Blocking issues escalated same-day to Tech Lead

---

**Version**: 1.0  
**Last Updated**: April 9, 2026  
**Next Update**: End of Week 1

