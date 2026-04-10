# Job Description: Tech Lead / CTO

**Company**: GovBid (AI-Powered Government Procurement Platform)  
**Position**: Tech Lead / CTO  
**Location**: Bangalore (or remote with quarterly in-person)  
**Salary**: ₹20-25 lakhs/year + benefits  
**Start Date**: Week 1 (Immediate)  
**Reports To**: CEO/Founder

---

## About GovBid

GovBid is a B2B SaaS platform transforming government procurement in India. We empower **50,000+ vendors** to automatically discover, evaluate, and win government contracts across GeM, UPNISHAD, e-Tendering, and other portals.

**Problem**: Indian vendors spend 2-5 days manually preparing bids with only 15% win rates.  
**Solution**: GovBid automates bid generation in 2-3 hours with 2-2.5x better win rates using Claude AI.

**Market**: ₹500+ crore TAM across 50,000+ vendors  
**Phase 1 Goal**: Launch MVP with 50-100 paid subscriptions, ₹30-50 lakh MRR by Week 12  
**Year 3 Goal**: ₹3-5 crore ARR

---

## The Role

You are the **Technical Leader** for GovBid. You own the entire technical architecture, code quality, infrastructure, and team growth. You make technology decisions, mentor engineers, and ensure we build a scalable, secure platform.

You're a hands-on CTO who codes, reviews pull requests, makes architectural decisions, and leads by example.

### Key Responsibilities

1. **Technical Architecture & Design**
   - Design scalable backend architecture (FastAPI + Python)
   - Design database schema (PostgreSQL with multi-tenancy via RLS)
   - Design API layer (35+ REST endpoints)
   - Plan integration with external services (Claude API, GeM API, payment gateways)
   - Review and validate technical design for Phase 1 (provided in TECHNICAL_SPEC_GOVBID.md)

2. **Technology Stack & Infrastructure**
   - Oversee tech stack: React.js, FastAPI, PostgreSQL, Redis, Elasticsearch, Claude API
   - Setup AWS infrastructure (ECS, RDS, S3, CloudFront)
   - Implement Infrastructure as Code (Terraform)
   - Setup CI/CD pipeline (GitHub Actions)
   - Configure monitoring, logging, alerting (Datadog or CloudWatch)
   - Plan for scalability (from 10 users → 20,000+ users)

3. **Code Quality & Standards**
   - Establish coding standards and best practices
   - Conduct code reviews (ensure >80% test coverage)
   - Implement automated testing framework (pytest, Jest)
   - Setup pre-commit hooks, linting, formatting
   - Maintain technical documentation (API docs, architecture guides)

4. **Team Leadership & Mentoring**
   - Hire Backend Engineer, Frontend Engineer, DevOps Engineer
   - Mentor engineers on architecture and best practices
   - Conduct architecture reviews and technical discussions
   - Lead Wednesday 2 PM tech sync meetings
   - Support engineers in technical problem-solving

5. **Security & Compliance**
   - Implement authentication & authorization (JWT, OAuth)
   - Ensure data encryption (AES-256 for sensitive data)
   - Implement audit logging and compliance checks
   - Regular security reviews and penetration testing
   - GDPR/Data protection compliance for vendor data

6. **DevOps & Deployment**
   - Setup development, staging, and production environments
   - Implement deployment pipeline (automated testing → staging → production)
   - Plan rollback procedures and disaster recovery
   - Setup database migrations and versioning
   - Monitor uptime, performance, and error rates (99.9%+ target)

7. **Performance & Optimization**
   - Optimize database queries (target: <100ms per request)
   - Implement caching layer (Redis)
   - Optimize frontend performance (code splitting, lazy loading)
   - Setup load testing and performance monitoring
   - Plan for scalability bottlenecks

8. **Technical Roadmap**
   - Create Phase 1 technical roadmap (12 weeks)
   - Plan database migrations and schema evolution
   - Identify technical debt and manage it proactively
   - Plan for Phase 2 integrations (GeM API, real-time notifications)
   - Prepare scalability plan for 20,000+ concurrent users

---

## Required Qualifications

1. **Software Development Experience** (7+ years)
   - 7+ years building production web applications
   - Shipped at least 2-3 commercial products
   - Experience scaling systems from 0 → 1M+ users
   - Comfortable with rapid execution and iteration

2. **Full-Stack Capabilities** (Required)
   - **Backend**: Python, FastAPI (or Django/Flask), REST APIs
   - **Frontend**: JavaScript/TypeScript, React.js, state management (Redux)
   - **Databases**: PostgreSQL, SQL optimization, schema design
   - **Infrastructure**: AWS (ECS, RDS, S3, Lambda), Docker, Terraform

3. **AWS & Cloud Infrastructure** (Required)
   - Production experience with AWS (ECS, RDS, S3, CloudFront, Route53)
   - Infrastructure as Code (Terraform or CloudFormation)
   - Understanding of networking, security groups, VPCs
   - Experience with RDS administration and backups
   - Comfortable with Docker and containerization

4. **Database Design & Optimization** (Required)
   - PostgreSQL schema design and optimization
   - Query optimization, indexing strategies
   - Understanding of ACID transactions and consistency
   - Experience with database migrations and versioning
   - Comfortable with multi-tenancy patterns (Row-Level Security)

5. **DevOps & CI/CD** (Required)
   - GitHub/Git workflow and best practices
   - CI/CD pipeline design (GitHub Actions)
   - Deployment automation and rollback strategies
   - Monitoring, logging, alerting setup
   - Comfortable with Docker, containerization, orchestration

6. **Code Quality & Leadership** (Required)
   - Strong code reviewer who mentors others
   - Advocate for testing (unit, integration, e2e)
   - Experience leading technical teams (3-5 engineers)
   - Comfortable making architectural tradeoffs
   - Passion for clean code and maintainability

7. **Technical Depth in Key Areas**
   - **APIs**: RESTful API design, API versioning, rate limiting
   - **Authentication**: JWT, OAuth, session management
   - **Performance**: Caching strategies (Redis), query optimization
   - **Scalability**: Load balancing, database replication, async processing

---

## Nice-to-Have Qualifications

- **ML/AI Integration** (Nice to Have)
  - Experience integrating LLM APIs (OpenAI, Claude, Anthropic)
  - Understanding of prompt engineering
  - Experience with embeddings and vector databases (Pinecone, Milvus)

- **Real-Time Systems** (Nice to Have)
  - Experience with WebSockets, Socket.io, real-time notifications
  - Pub/Sub architecture (Redis Pub/Sub, RabbitMQ)
  - Real-time data processing

- **Async Processing** (Nice to Have)
  - Celery, RQ, or Airflow experience
  - Background job scheduling and processing
  - Message queues and event-driven architecture

- **SaaS Experience** (Nice to Have)
  - Built B2B SaaS products
  - Multi-tenancy implementation
  - Subscription billing integration (Razorpay, Stripe)
  - Experience with customer data isolation

- **Government/Procurement Domain** (Nice to Have)
  - Familiarity with GeM, UPNISHAD, e-Tendering platforms
  - Understanding of government procurement workflows
  - Integration with government APIs

- **Startup/Scale-up Experience** (Nice to Have)
  - Founded a startup or early CTO at a Series A/B company
  - Experience building products with limited resources
  - Comfortable with equity and founder dynamics

---

## What We're Looking For (Culture & Traits)

✓ **Systems Thinker** — You see the big picture and understand how components interact  
✓ **Pragmatic** — You make practical decisions (not over-engineered solutions)  
✓ **Bias Toward Action** — You ship code, not just design  
✓ **Mentoring Mindset** — You help engineers grow and share knowledge  
✓ **Hands-On** — You code and don't just manage; you review PRs, debug production issues  
✓ **Security Conscious** — You think about threats and build secure systems  
✓ **Scalability Focused** — You design for 10x growth from day 1  
✓ **Owner Mentality** — You take pride in code quality and uptime

---

## Technical Stack (What You'll Work With)

```
Frontend:       React.js 18+ | TypeScript | Redux Toolkit | Tailwind CSS
Backend:        FastAPI 0.95+ | Python 3.11+ | Pydantic | SQLAlchemy
Database:       PostgreSQL 15+ | Redis 7+ | Elasticsearch 8+
Infrastructure: AWS (ECS, RDS, S3, CloudFront) | Terraform | Docker
AI/ML:          Claude API (Anthropic) | Vector embeddings (Pinecone)
DevOps:         GitHub Actions | Datadog | Docker Compose
Mobile:         React Native (future phases)
```

See [TECHNICAL_SPEC_GOVBID.md](../docs/govbid-pdr/TECHNICAL_SPEC_GOVBID.md) for complete architecture.

---

## Compensation & Benefits

**Salary**: ₹20-25 lakhs/year (based on experience)

**Benefits**:
- Health Insurance (company-paid, covers family)
- Leave: 20 days PTO + national holidays
- Flexible work hours (core hours: 10 AM - 6 PM)
- Office + Remote flexibility (remote-friendly after first month)
- Professional development budget: ₹20K/year (conferences, courses)
- Performance bonus: 10-20% of salary based on Phase 1 metrics

**Equity** (pending board approval):
- 1-1.5% ESOP (vesting over 4 years, 1-year cliff)
- Founder-friendly terms with acceleration provisions

**Why Join**:
- Be CTO of a ₹500+ crore market opportunity
- Lead technical team from day 1 with high autonomy
- Shape architecture and engineering culture
- Work on AI/ML at scale (Claude API integration)
- See your systems impact 50,000+ vendors
- Fast-moving, high-impact role (1 architectural decision = millions of revenue impact)

---

## Interview Process

**Round 1**: Phone Screen (30 min)
- Background, motivation, startup experience
- Technical depth overview (your recent projects)
- Quick architecture discussion
- Scheduling next round

**Round 2**: Technical Case Study (90 min)
- Design a scalable system (e.g., "Design tender matching for 1M vendors")
- Discuss tradeoffs, tech choices, scalability
- Your approach to solving ambiguous problems
- Live coding (small algorithm or data structure problem)

**Round 3**: Architecture Deep Dive (60 min)
- Review of GovBid technical spec (provided in advance)
- Your feedback on proposed architecture
- How you'd approach Phase 1 implementation
- DevOps and infrastructure design discussion

**Round 4**: Leadership & Culture (45 min)
- CEO/Founder on vision, expectations, founding story
- Your experience leading teams
- How you handle technical decisions under pressure
- Startup mindset and expectations

**Reference Checks**: 2-3 technical references (previous CTOs, engineering leads)

**Timeline**: Week 0 recruiting → Offer by end of Week 1 → Start Week 1 Day 1

---

## First 30 Days

**Week 1**:
- Onboarding, meet team members
- Read all technical documentation (TECHNICAL_SPEC_GOVBID.md)
- Review Phase 1 architecture and tech stack decisions
- Setup development environment locally
- Conduct architecture alignment with Product Lead
- Prepare for Sprint 1-2 planning

**Week 2**:
- Lead database schema design (based on spec)
- Setup PostgreSQL locally with seed data
- Create FastAPI boilerplate project structure
- Setup GitHub repos and CI/CD pipeline
- Configure Docker and Docker Compose
- Architecture review meeting with team

**Week 3-4**:
- Lead development of Sprint 3-4 features (auth, profiles)
- Mentor Backend Engineer on API design
- Conduct code reviews and establish standards
- Monitor test coverage and code quality
- Setup staging environment
- Begin AWS infrastructure setup

---

## Success Criteria (12 Weeks)

✓ MVP shipped to 100+ paying vendors  
✓ Production uptime: 99.9%+ (SLA met)  
✓ Database queries: <100ms average  
✓ Test coverage: >80% (backend & frontend)  
✓ Zero critical security vulnerabilities  
✓ Scalable from 100 → 20,000+ concurrent users  
✓ Team of 3 engineers productive and growing  
✓ All Phase 1 technical features implemented  
✓ DevOps pipeline fully automated  
✓ Documentation complete and maintained  

---

## How to Apply

**Email**: hiring@govbid.co  
**Subject**: "Tech Lead Application - [Your Name]"

**Include**:
1. Resume/CV (highlight scale projects, team size led)
2. Cover letter (why GovBid, why now, what excites you)
3. GitHub profile or code samples (3-5 recent projects)
4. Brief case study: "Design a scalable tender matching system for 50,000 vendors" (1-2 pages)
5. LinkedIn profile

**Timeline**:
- Applications reviewed: Ongoing (Week 0)
- Interviews: Week 0-1
- Offers: End of Week 1
- Start: Week 1, Day 1

---

## Questions?

**About the role**: hiring@govbid.co  
**About GovBid**: Check [PDR_GOVBID_UNIVERSAL.md](../docs/govbid-pdr/PDR_GOVBID_UNIVERSAL.md)  
**About tech stack**: Check [TECHNICAL_SPEC_GOVBID.md](../docs/govbid-pdr/TECHNICAL_SPEC_GOVBID.md)  
**About infrastructure**: See [TECHNICAL_SPEC_GOVBID.md](../docs/govbid-pdr/TECHNICAL_SPEC_GOVBID.md) Section 8 (DevOps)  
**About the timeline**: Check [SPRINT_PLAN.md](SPRINT_PLAN.md)

---

**Version**: 1.0  
**Last Updated**: April 9, 2026  
**Posting Date**: Week 0 (Immediate)  
**Position Open Until**: Filled
