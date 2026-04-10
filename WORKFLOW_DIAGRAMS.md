# TenderBot: Detailed Workflow Diagrams

---

## WORKFLOW 1: Company Onboarding (Registration → Full Setup)

```
┌─────────────────────────────────────────────────────────────────────┐
│           COMPLETE ONBOARDING WORKFLOW (Days 1-6)                  │
└─────────────────────────────────────────────────────────────────────┘

                          START: User Visits www.tenderbot.com
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │    STEP 1: REGISTRATION (5 min)  │
                    ├──────────────────────────────────┤
                    │ • Enter Email                    │
                    │ • Enter Password (8+ chars)      │
                    │ • Verify Email (OTP)             │
                    │ • Accept Terms & Conditions      │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │  STEP 2: COMPANY PROFILE (15 min)│
                    ├──────────────────────────────────┤
                    │ • Company Name                   │
                    │ • GST Number (auto-validate)     │
                    │ • License Grade (dropdown)       │
                    │ • HQ City/State                  │
                    │ • Turnover (Last 3 years)        │
                    │ • Primary Contact Info           │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │  STEP 3: CAPABILITY MATRIX (10min)│
                    ├──────────────────────────────────┤
                    │ • Voltage Levels                 │
                    │   ☐ 110kV ☐ 66kV ☐ 33kV ☐ 11kV │
                    │ • Equipment Types                │
                    │   ☐ Transformers ☐ CBs           │
                    │   ☐ Switchgear ☐ Reactors       │
                    │ • Specialization (multi-select)  │
                    │ • Max Concurrent Projects        │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │  STEP 4: PRICING STRATEGY (10min) │
                    ├──────────────────────────────────┤
                    │ • Standard Markup % (e.g., 10%)   │
                    │ • Min Profit Margin % (e.g., 8%)  │
                    │ • Cost Breakdown (Material %)     │
                    │ • GST Treatment (Include/Exclude) │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │  STEP 5: DOCUMENT UPLOAD (15 min) │
                    ├──────────────────────────────────┤
                    │ • GST Certificate (PDF)          │
                    │ • License (Image/PDF)            │
                    │ • ISO Certificates (if any)      │
                    │ • Insurance (optional)           │
                    │ • Past Project Photos (3-5)      │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │  STEP 6: TEAM SETUP (10 min)      │
                    ├──────────────────────────────────┤
                    │ • Add Team Members (Email)        │
                    │ • Assign Roles:                  │
                    │   - Admin (all access)            │
                    │   - Bid Manager (create bids)     │
                    │   - Finance (approve costs)       │
                    │   - Viewer (read-only)            │
                    │ • Send Invite Emails              │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │  STEP 7: FIRST TENDER DEMO (20min)│
                    ├──────────────────────────────────┤
                    │ • Load sample tender              │
                    │ • Walk through: Discover → Match  │
                    │   → Bid Generation → Approval     │
                    │ • Show generated BOQ              │
                    │ • Show PDF output                 │
                    │ • Answer questions                │
                    └──────────────────────────────────┘
                                      │
                                      ↓
                    ┌──────────────────────────────────┐
                    │    ✓ ACCOUNT ACTIVATED           │
                    │      Ready to Start Bidding!      │
                    └──────────────────────────────────┘

            Estimated Time to Full Setup: 60-90 minutes
            Free Trial Period: 14 days (5 tender submissions)
```

---

## WORKFLOW 2: Tender Discovery & Monitoring

```
┌─────────────────────────────────────────────────────────────────────┐
│          TENDER DISCOVERY: AUTO-SOURCING & ALERTING                │
└─────────────────────────────────────────────────────────────────────┘

                    ┌─────────────────────────────────┐
                    │  TENDER PORTAL MONITORING (24/7) │
                    └─────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │                   │
            ┌───────▼────────┐   ┌─────▼──────────┐
            │  GeM Portal    │   │  KPTCL Portal  │
            │  (API/Scrape)  │   │  (Web Scrape)  │
            └────────┬───────┘   └────────┬───────┘
                     │                    │
                     │         ┌──────────┘
                     │         │
            ┌────────┴─────────▼───────┐
            │   Other State Portals    │
            │  (TN, AP, MH, etc.)      │
            └─────────────┬────────────┘
                          │
                          ↓
            ┌─────────────────────────────┐
            │  TenderBot Data Lake        │
            │  (Hourly Update)            │
            ├─────────────────────────────┤
            │ • Extract tender details    │
            │ • Parse specs & requirements│
            │ • Calculate estimated value │
            │ • Identify key dates        │
            └──────────┬──────────────────┘
                       │
                       ↓
            ┌─────────────────────────────┐
            │  AI Matching Engine         │
            │  (For Each Company)         │
            ├─────────────────────────────┤
            │ 1. Check Voltage Level      │
            │ 2. Check Equipment Type     │
            │ 3. Check Value Range        │
            │ 4. Check Location           │
            │ 5. Check PQ Criteria        │
            └──────────┬──────────────────┘
                       │
           ┌───────────┼───────────┐
           │           │           │
        MATCH ✓     PARTIAL    REJECT
           │           │           │
           ↓           ↓           ↓
    ┌─────────┐  ┌──────────┐  [No Action]
    │ Alert! │  │ Review?  │
    └────┬────┘  └──────┬───┘
         │              │
         ↓              ↓
    [Send Notification]
    • Email alert
    • SMS (if enabled)
    • In-App notification
    • Dashboard highlight
         │
         ↓
    ┌─────────────────────────────────┐
    │  Tender Dashboard               │
    ├─────────────────────────────────┤
    │  ACTIVE TENDERS (For Your Company)
    │  ┌─────────────────────────────┐
    │  │ Tender 1: 110kV CB Supply   │
    │  │ Days Left: 15               │
    │  │ Est. Value: ₹50 lakhs       │
    │  │ Match Score: 95%            │
    │  │ [START BID] [MORE INFO]     │
    │  └─────────────────────────────┘
    │  ┌─────────────────────────────┐
    │  │ Tender 2: Transformer 33kV  │
    │  │ Days Left: 8 ⚠️  (URGENT)   │
    │  │ Est. Value: ₹1.2 cr         │
    │  │ Match Score: 88%            │
    │  │ [START BID] [MORE INFO]     │
    │  └─────────────────────────────┘
    │  [View All] [Filters] [Save Searches]
    └─────────────────────────────────┘
```

---

## WORKFLOW 3: Tender Details & Compliance Check

```
┌─────────────────────────────────────────────────────────────────────┐
│     TENDER DETAILS VIEW: PARSING & COMPLIANCE VALIDATION            │
└─────────────────────────────────────────────────────────────────────┘

User Clicks "View Details" on a Tender

                          ↓
        ┌───────────────────────────────────┐
        │  TENDER DETAILS PAGE              │
        ├───────────────────────────────────┤
        │ Tender ID: #12345                 │
        │ Title: 110kV CB Supply & Install  │
        │ Published: Apr 1, 2026            │
        │ Bid Due: Apr 15, 2026             │
        │ Estimated Value: ₹50 lakhs        │
        │                                   │
        │ [DETAILS] [COMPLIANCE] [HISTORY]  │
        └───────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          │               │               │
          ↓               ↓               ↓
    ┌─────────────┐ ┌──────────┐  ┌─────────────┐
    │  DETAILS    │ │COMPLIANCE│  │  HISTORY    │
    ├─────────────┤ ├──────────┤  ├─────────────┤
    │ Scope       │ │PQ Check  │  │Market Trends│
    │ Tech Specs  │ │Norms     │  │Competitor   │
    │ Timeline    │ │Document  │  │Avg Bid Rate │
    │ Location    │ │Safety    │  │Win %        │
    └─────────────┘ └────┬─────┘  └─────────────┘
                         │
                         ↓
            ┌────────────────────────┐
            │ COMPLIANCE CHECK       │
            ├────────────────────────┤
            │ ☐ License Grade OK     │
            │   (Super → ✓ Can bid)  │
            │                        │
            │ ☐ Turnover > Tender    │
            │   (₹2cr > ₹50L → ✓)    │
            │                        │
            │ ☐ 110kV Experience     │
            │   (Your profile → ✓)   │
            │                        │
            │ ☐ IS 1361 Compliant    │
            │   (Check specs → ✓)    │
            │                        │
            │ ⚠️ GST Audit Status     │
            │   (No active audit → ✓)│
            │                        │
            │ ⚠️ No Debarment        │
            │   (Not listed → ✓)     │
            │                        │
            │ ═══════════════════════│
            │ OVERALL: ✓ ELIGIBLE    │
            │ Match Score: 92%       │
            │                        │
            │ [WARNINGS: 0]          │
            │ [PROCEED TO BID]       │
            └────────────────────────┘
```

---

## WORKFLOW 4: Bid Generation (Core Intelligence)

```
┌─────────────────────────────────────────────────────────────────────┐
│    BID GENERATION: FROM TENDER → COMPLETE BID DOCUMENT (2-3 hours)  │
└─────────────────────────────────────────────────────────────────────┘

User Clicks: "START BID"

            ↓
┌───────────────────────────────────┐
│  STEP 1: AI TENDER PARSING        │
├───────────────────────────────────┤
│ • Extract Technical Specifications│
│ • Identify Equipment List         │
│ • Parse Timeline Requirements     │
│ • Extract Compliance Checklist    │
│ • Calculate Estimated BOQ         │
│                                   │
│ Processing Time: 2-5 minutes      │
│ Accuracy: 95%+                    │
└──────────────────┬────────────────┘
                   ↓
┌───────────────────────────────────┐
│  STEP 2: BOQ AUTO-GENERATION      │
├───────────────────────────────────┤
│ Input: Tender Specs               │
│        (e.g., "110kV Circuit       │
│         Breaker, 3-Phase,          │
│         SF6, with control")        │
│                                   │
│ Lookup: master_prices.csv         │
│         + Company rates           │
│                                   │
│ Output:                           │
│ ┌─────────────────────────────┐  │
│ │ Item: 110kV CB, 3P, SF6     │  │
│ │ Qty: 1 Each                 │  │
│ │ Unit Rate: ₹5,50,000        │  │
│ │ Total: ₹5,50,000            │  │
│ ├─────────────────────────────┤  │
│ │ Item: Control Cabinet       │  │
│ │ Qty: 1 Set                  │  │
│ │ Unit Rate: ₹50,000          │  │
│ │ Total: ₹50,000              │  │
│ ├─────────────────────────────┤  │
│ │ Item: Transportation        │  │
│ │ Qty: 1 Lot                  │  │
│ │ Est Rate: ₹25,000           │  │
│ │ Total: ₹25,000              │  │
│ └─────────────────────────────┘  │
│                                   │
│ Subtotal: ₹6,25,000               │
└──────────────────┬────────────────┘
                   ↓
┌───────────────────────────────────┐
│  STEP 3: COST ESTIMATION          │
├───────────────────────────────────┤
│                                   │
│ Material Cost:    ₹6,25,000       │
│ + Labor (12%):     ₹75,000        │
│ + Contingency (5%): ₹31,250       │
│ ───────────────────────────        │
│ Base Cost:        ₹7,31,250       │
│                                   │
│ + Company Markup (10%): ₹73,125   │
│ ────────────────────────────────  │
│ Pre-GST Cost:     ₹8,04,375       │
│                                   │
│ + GST (18%):      ₹1,44,788       │
│ ════════════════════════════════  │
│ FINAL BID VALUE:  ₹9,49,163       │
│                                   │
│ ═══════════════════════════════   │
│ MARGIN: ₹2,23,913 (23.6%)         │
│ PROFITABILITY: ✓ GOOD            │
└──────────────────┬────────────────┘
                   ↓
┌───────────────────────────────────┐
│  STEP 4: COMPLIANCE DOCUMENTS     │
├───────────────────────────────────┤
│ Auto-Generate:                    │
│ • Method Statement                │
│   - Approach & execution plan     │
│   - Team structure                │
│   - Timeline                      │
│                                   │
│ • Quality Assurance Plan          │
│   - Testing protocols             │
│   - Safety measures               │
│   - Certification process         │
│                                   │
│ • Mobilization Plan               │
│   - Resource allocation           │
│   - Workshop setup                │
│   - Logistics                     │
│                                   │
│ • Experience Certificate          │
│   - Auto-pull from company DB     │
│   - Similar projects (3-5)        │
│   - Client references             │
│                                   │
│ • Safety & Environmental Plan     │
│   - IS compliance checklist       │
│   - Safety measures               │
│   - Environmental guidelines      │
└──────────────────┬────────────────┘
                   ↓
┌───────────────────────────────────┐
│  STEP 5: BID REVIEW & EDITING     │
├───────────────────────────────────┤
│ Bid Manager Reviews:              │
│ • BOQ items (adjust if needed)    │
│ • Cost estimates                  │
│ • Compliance docs                 │
│ • Pricing strategy                │
│                                   │
│ Editable Fields:                  │
│ • Item descriptions               │
│ • Unit rates (override base price)│
│ • Additional items (add manually) │
│ • Method statement (customize)    │
│ • Remove irrelevant docs          │
│                                   │
│ Time: 15-30 minutes               │
│ Status: DRAFT                     │
└──────────────────┬────────────────┘
                   ↓
┌───────────────────────────────────┐
│  STEP 6: COMPLIANCE CHECK (Auto)  │
├───────────────────────────────────┤
│ System Validates:                 │
│ • ✓ All mandatory docs present    │
│ • ✓ BOQ matches tender specs      │
│ • ✓ Cost within budget (if any)   │
│ • ✓ GST calculated correctly      │
│ • ✓ Company credentials valid     │
│ • ✓ No debarment issues           │
│                                   │
│ Status: READY FOR APPROVAL        │
└──────────────────┬────────────────┘
                   ↓
        ┌──────────────────┐
        │  SUBMIT FOR      │
        │  APPROVAL        │
        │                  │
        │  Route to:       │
        │  1. PM (Tech OK?)│
        │  2. Finance      │
        │     (Cost OK?)   │
        │  3. Admin        │
        │     (Final OK?)  │
        └────────┬─────────┘
                 ↓
    [See Workflow 5: Approval Process]
```

---

## WORKFLOW 5: Multi-Level Approval & Submission

```
┌─────────────────────────────────────────────────────────────────────┐
│      APPROVAL WORKFLOW: DRAFT → APPROVED → SUBMITTED                │
└─────────────────────────────────────────────────────────────────────┘

Bid Status: DRAFT (Ready for Review)

                    ↓
        ┌─────────────────────────┐
        │ LEVEL 1: PROJECT MGMT   │
        ├─────────────────────────┤
        │ PM Receives Notification│
        │ (Email + In-App)        │
        │                         │
        │ Views:                  │
        │ • Technical specs       │
        │ • Method statement      │
        │ • Timeline              │
        │ • Resource plan         │
        │                         │
        │ Action:                 │
        │ ┌─────────────────────┐│
        │ │ [✓ APPROVE]        ││
        │ │ [? REQUEST CHANGES]││
        │ │ [✗ REJECT]         ││
        │ └─────────────────────┘│
        │                         │
        │ Comments:               │
        │ "Timeline too tight.    │
        │  Reduce delivery plan." │
        └────────────┬────────────┘
                     │
            ┌────────┴────────┐
            │                 │
       APPROVE           REJECT/CHANGE
            │                 │
            ↓                 ↓
    ┌─────────────┐  [Return to Bid Mgr]
    │LEVEL 2:     │  [Review & Revise]
    │FINANCE      │  [Resubmit]
    └──────┬──────┘
           │
        ┌──────────────────────┐
        │LEVEL 2: FINANCE      │
        ├──────────────────────┤
        │Finance Lead Reviews: │
        │ • Cost breakdown     │
        │ • Profit margin      │
        │ • GST calculation    │
        │ • Working capital    │
        │ • Price competency   │
        │                      │
        │Action:               │
        │ [✓ APPROVE]          │
        │ [? ADJUST COST]      │
        │ [✗ REJECT]           │
        │                      │
        │ Comments:            │
        │ "Markup too high. Try│
        │  reducing labor %."   │
        └────────┬─────────────┘
                 │
         ┌───────┴───────┐
         │               │
     APPROVE         REJECT/CHANGE
         │               │
         ↓               ↓
  ┌────────────────┐  [Bid Mgr Revises]
  │LEVEL 3: ADMIN │  [Cost recalc]
  │FINAL APPROVAL │  [Resubmit]
  └────────┬───────┘
           │
        ┌──────────────────────────┐
        │FINAL APPROVAL: ADMIN     │
        ├──────────────────────────┤
        │ Director/Admin Reviews:  │
        │ • Overall strategy       │
        │ • Competitive position   │
        │ • Risk assessment        │
        │ • Company rep impact     │
        │                          │
        │Action:                   │
        │ [✓ APPROVE & SUBMIT]     │
        │ [? SEND BACK]            │
        │ [✗ REJECT]               │
        │                          │
        │ "Approved. Generate PDF &│
        │  submit to portal."      │
        └────────┬─────────────────┘
                 │
              APPROVE
                 │
                 ↓
        ┌──────────────────────────┐
        │PDF GENERATION & PACKAGING│
        ├──────────────────────────┤
        │ • Format BOQ as PDF      │
        │ • Add compliance docs    │
        │ • Create cover letter    │
        │ • Add company stamp/sig  │
        │ • Compress all files     │
        └────────┬─────────────────┘
                 │
                 ↓
        ┌──────────────────────────┐
        │ SUBMISSION TO PORTAL     │
        ├──────────────────────────┤
        │ • Manual: Download & go  │
        │   to portal, upload      │
        │ • Semi-auto: One-click   │
        │   submit to GeM (API)    │
        │ • Confirm submission     │
        │ • Log reference number   │
        └────────┬─────────────────┘
                 │
                 ↓
        ┌──────────────────────────┐
        │ ✓ BID SUBMITTED          │
        │ Status: SUBMITTED        │
        │ Tender Ref: #12345       │
        │ Submitted: Apr 14, 2026  │
        │ Due Date: Apr 15, 2026   │
        │ Days to Close: 1         │
        │                          │
        │ [Track Response]         │
        │ [View PDF]               │
        │ [Add Notes]              │
        └──────────────────────────┘
```

---

## WORKFLOW 6: Tender Tracking & Results

```
┌─────────────────────────────────────────────────────────────────────┐
│     TENDER TRACKING: SUBMISSION → RESULT → ANALYTICS                │
└─────────────────────────────────────────────────────────────────────┘

After Bid Submitted

            ↓
┌─────────────────────────────────────┐
│  TENDER TRACKING DASHBOARD          │
├─────────────────────────────────────┤
│  MY SUBMITTED BIDS (Last 30 Days)   │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ Tender: 110kV CB Supply       │  │
│  │ Status: SUBMITTED ✓           │  │
│  │ Submitted: Apr 14, 6:30 PM    │  │
│  │ Bid Value: ₹9,49,163          │  │
│  │ Days to Close: 1              │  │
│  │ Expected Result: Apr 20       │  │
│  │                               │  │
│  │ [View Details] [Track Status] │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ Tender: Transformer 33kV      │  │
│  │ Status: WON ✓✓✓               │  │
│  │ Submitted: Apr 8              │  │
│  │ Bid Value: ₹12,50,000         │  │
│  │ Result: Apr 18                │  │
│  │ Margin Realized: ₹2,85,000    │  │
│  │ Next: Issue PO                │  │
│  │                               │  │
│  │ [View Contract] [Schedule]    │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ Tender: Switchgear 11kV       │  │
│  │ Status: REJECTED ✗            │  │
│  │ Submitted: Apr 5              │  │
│  │ Bid Value: ₹8,00,000          │  │
│  │ Result: Apr 12                │  │
│  │ Reason: PQ Criteria - License │  │
│  │         not updated           │  │
│  │                               │  │
│  │ [View Feedback] [Analyze]     │  │
│  └───────────────────────────────┘  │
│                                     │
│ [Sort] [Filter] [Export]            │
└─────────────────────────────────────┘

                    │
                    ├─────────────────────────────────┐
                    │                                 │
                    ↓                                 ↓
        ┌──────────────────────┐      ┌────────────────────────────┐
        │  ANALYTICS DASHBOARD │      │  WIN/LOSS ANALYSIS         │
        ├──────────────────────┤      ├────────────────────────────┤
        │                      │      │  Total Bids: 45            │
        │ Bids Submitted: 45   │      │  Won: 12 (26.7%)           │
        │ Won: 12 (26.7%)      │      │  Lost: 28 (62.2%)          │
        │ Lost: 28 (62.2%)     │      │  Awaiting: 5 (11.1%)       │
        │ Awaiting: 5 (11.1%)  │      │                            │
        │                      │      │  Target: 40% win rate      │
        │ Total Value:         │      │  Current: 26.7% (Need +13%)│
        │ ₹1.25 crores         │      │                            │
        │                      │      │  Success Factors:          │
        │ Won Value:           │      │  • 110kV: 60% win rate ✓   │
        │ ₹42 lakhs (34%)      │      │  • Power Sys: 15% win ✗    │
        │                      │      │  • High Value: 30% win ~   │
        │ Avg Margin:          │      │                            │
        │ 21.5%                │      │  Recommendations:          │
        │                      │      │  • Focus on 110kV market   │
        │ Margins Won:         │      │  • Improve Power Sys docs  │
        │ 28% (better)         │      │  • Competitive pricing ++  │
        │                      │      │                            │
        │ Margins Lost:        │      │  [Detailed Report]         │
        │ 18% (lower)          │      │  [Export CSV]              │
        │                      │      │  [Share with Team]         │
        └──────────────────────┘      └────────────────────────────┘
```

---

## WORKFLOW 7: Admin Dashboard (Platform Operations)

```
┌─────────────────────────────────────────────────────────────────────┐
│    ADMIN DASHBOARD (Company Owner/Director View)                    │
└─────────────────────────────────────────────────────────────────────┘

Main Menu:
├─ Dashboard (KPIs)
├─ Tender Management
├─ Bid Management
├─ Team Management
├─ Reports & Analytics
├─ Settings & Configuration
└─ Billing & Subscription

                        ↓
        ┌─────────────────────────────────┐
        │ COMPANY DASHBOARD (Real-time)   │
        ├─────────────────────────────────┤
        │                                 │
        │ KEY METRICS:                    │
        │ ┌─────────────────────────────┐│
        │ │ Subscription Status: ACTIVE ││
        │ │ Plan: Professional          ││
        │ │ Renewal Date: May 9, 2026   ││
        │ │ Days Left: 30               ││
        │ │ Renewals: Auto (Razorpay)   ││
        │ └─────────────────────────────┘│
        │                                 │
        │ ACTIVITY THIS MONTH:            │
        │ ┌─────────────────────────────┐│
        │ │ Bids Created: 8             ││
        │ │ Bids Submitted: 7           ││
        │ │ Bids Won: 2                 ││
        │ │ Avg Processing Time: 2.5h   ││
        │ │ Team Active Users: 4/5      ││
        │ └─────────────────────────────┘│
        │                                 │
        │ REVENUE IMPACT:                 │
        │ ┌─────────────────────────────┐│
        │ │ Bids Won Value: ₹42 lakhs   ││
        │ │ Est. Company Margin: ₹9L    ││
        │ │ Cost (Monthly Sub): ₹9,999  ││
        │ │ ROI: 90x (in 2 months)      ││
        │ └─────────────────────────────┘│
        │                                 │
        │ ALERTS:                         │
        │ ⚠️  GST Certificate expires    ││
        │     in 90 days (Jul 9)         ││
        │ ⚠️  1 bid awaiting approval    ││
        │     since 2 days               ││
        │ ✓  All team members active    ││
        └─────────────────────────────────┘

                    │
        ┌───────────┴──────────────┬──────────────┐
        │                          │              │
        ↓                          ↓              ↓
┌──────────────────┐  ┌──────────────────┐  ┌────────────────┐
│ TEAM MANAGEMENT  │  │ COMPANY PROFILE  │  │BILLING & USAGE │
├──────────────────┤  ├──────────────────┤  ├────────────────┤
│ Team Members:    │  │ Company Name:    │  │ Plan: Prof.    │
│ • Owner          │  │ Vijaya Elect.    │  │ ₹9,999/month   │
│ • Bid Mgr (3)    │  │ License: Super   │  │                │
│ • Finance Lead   │  │ Turnover: ₹5cr   │  │ Usage:         │
│ • Viewer         │  │ Specialization:  │  │ Submissions:   │
│                  │  │ 110kV, 66kV      │  │ 7/25 (28%)     │
│ [Add Member]     │  │                  │  │ Users: 4/5     │
│ [Invite]         │  │ [Edit Profile]   │  │ Storage: 45%   │
│ [Permissions]    │  │ [Update License] │  │                │
│ [Remove]         │  │ [Upload Docs]    │  │ [Upgrade Plan] │
│                  │  │                  │  │ [Invoice History
│ Activity Log:    │  │ Pricing Strategy:│  │ [Payment Method]
│ Today:           │  │ Markup: 10%      │  │                │
│ • 3 bids created │  │ Margin: 8%       │  │ Next Charge:   │
│ • 2 approved     │  │                  │  │ May 9, 2026    │
│ • 1 submitted    │  │ [Update Settings]│  │                │
└──────────────────┘  └──────────────────┘  └────────────────┘
```

---

## WORKFLOW 8: Complete System Architecture Data Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│          COMPLETE DATA FLOW: End-to-End Architecture                │
└─────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│                         EXTERNAL SOURCES                             │
├──────────────────┬──────────────────┬─────────────────┬──────────────┤
│  GeM Portal      │  KPTCL Website   │  State Portals  │  Email Lists │
│  (Official API)  │  (Web Scraping)  │  (Portals)      │  (Alerts)    │
└────────┬─────────┴────────┬─────────┴────────┬────────┴──────┬───────┘
         │                  │                  │               │
         └──────────────────┴──────────────────┴───────────────┘
                            │
                    Data Ingestion Layer
                            │
         ┌──────────────────▼──────────────────┐
         │   Tender Data Lake (Raw)            │
         │   ├─ Tender Title/Description       │
         │   ├─ Technical Specs                │
         │   ├─ Timeline                       │
         │   ├─ Estimated Value                │
         │   ├─ Eligibility Criteria           │
         │   └─ Document Requirements          │
         └──────────────────┬──────────────────┘
                            │
         ┌──────────────────▼──────────────────────────────────┐
         │        AI Processing Layer (Claude API)            │
         ├───────────────────────────────────────────────────┤
         │                                                    │
         │  1. TENDER PARSING                                 │
         │     Extract specs → Structure into fields          │
         │                                                    │
         │  2. MATCHING ENGINE                                │
         │     Compare against company profile               │
         │     Output: Match Score (0-100%)                   │
         │                                                    │
         │  3. BOQ GENERATION                                 │
         │     Tender specs → Item mapping → Pricing          │
         │                                                    │
         │  4. COST ESTIMATION                                │
         │     Material + Labor + Markup + GST               │
         │                                                    │
         │  5. COMPLIANCE VALIDATION                          │
         │     Check against IS Standards, KVPP              │
         │                                                    │
         │  6. BID DOCUMENT GENERATION                        │
         │     Method Statement, QA Plan, Safety             │
         │                                                    │
         └──────────────────┬───────────────────────────────┘
                            │
         ┌──────────────────▼──────────────────┐
         │  Application Database (PostgreSQL)  │
         ├──────────────────────────────────────┤
         │                                      │
         │  ┌─ COMPANIES                        │
         │  │  ├─ Profile, License, Turnover   │
         │  │  ├─ Capability Matrix             │
         │  │  ├─ Pricing Strategy              │
         │  │  └─ Team Members                  │
         │  │                                  │
         │  ├─ TENDERS                         │
         │  │  ├─ Raw Tender Details            │
         │  │  ├─ Parsed Specifications         │
         │  │  ├─ Match Scores (per company)    │
         │  │  └─ Application History           │
         │  │                                  │
         │  ├─ BIDS                            │
         │  │  ├─ Draft Bids                    │
         │  │  ├─ BOQ Items                     │
         │  │  ├─ Cost Estimates                │
         │  │  ├─ Approval Status                │
         │  │  └─ Submission Status             │
         │  │                                  │
         │  ├─ DOCUMENTS                       │
         │  │  ├─ Company Documents (GST, etc) │
         │  │  ├─ Generated BOQs/PDFs           │
         │  │  ├─ Compliance Certificates       │
         │  │  └─ Version Control               │
         │  │                                  │
         │  ├─ ANALYTICS                       │
         │  │  ├─ Win/Loss Records              │
         │  │  ├─ Margin Tracking               │
         │  │  └─ Performance Metrics           │
         │  │                                  │
         │  └─ USERS & ROLES                   │
         │     ├─ Team Members                 │
         │     ├─ Permissions                  │
         │     └─ Activity Logs                │
         │                                      │
         └──────────────────┬──────────────────┘
                            │
         ┌──────────────────V──────────────────┐
         │   Cache Layer (Redis)               │
         │   ├─ Session Management              │
         │   ├─ Real-time Tender Feed           │
         │   ├─ Frequently Accessed Data        │
         │   └─ Background Job Queue            │
         └──────────────────┬──────────────────┘
                            │
         ┌──────────────────V──────────────────┐
         │   File Storage (AWS S3)             │
         │   ├─ Uploaded Documents (PDFs)      │
         │   ├─ Generated PDFs                 │
         │   ├─ Project Photos                 │
         │   └─ Backups                        │
         └──────────────────┬──────────────────┘
                            │
         ┌──────────────────V──────────────────┐
         │   Frontend Layer (React.js)         │
         ├──────────────────────────────────────┤
         │                                      │
         │   ┌─ Web App (Dashboard, Forms)     │
         │   │  ├─ Desktop Responsive          │
         │   │  └─ Tab/Mobile Responsive       │
         │   │                                │
         │   ├─ Mobile App (iOS/Android)      │
         │   │  ├─ Tender Alerts              │
         │   │  └─ Bid Tracking               │
         │   │                                │
         │   └─ API Gateway (FastAPI/Node)    │
         │      ├─ REST endpoints             │
         │      ├─ Real-time WebSockets       │
         │      └─ Rate Limiting              │
         │                                      │
         └──────────────────┬──────────────────┘
                            │
         ┌──────────────────V──────────────────┐
         │   Notification Engine               │
         ├──────────────────────────────────────┤
         │   ├─ Email (SendGrid/AWS SES)       │
         │   ├─ SMS (Twilio)                   │
         │   ├─ In-App Notifications           │
         │   └─ Push Notifications             │
         └──────────────────┬──────────────────┘
                            │
         ┌──────────────────V──────────────────┐
         │   External Integrations             │
         ├──────────────────────────────────────┤
         │   ├─ Payment Gateway (Razorpay)     │
         │   ├─ Email/GST Verification (APIs)  │
         │   ├─ GeM Portal (API)               │
         │   └─ Analytics (Mixpanel/GA)        │
         └──────────────────────────────────────┘
```

---

## Summary: Key Workflows at a Glance

| Workflow | Duration | Key Steps | Owner |
|----------|----------|-----------|-------|
| **Onboarding** | 60-90 min | Signup → Profile → Setup → Demo | New User |
| **Tender Discovery** | Continuous | Portal Monitoring → Parsing → Matching → Alert | System (AI) |
| **Bid Generation** | 2-3 hours | Parse → BOQ → Cost → Compliance → Review | Bid Manager |
| **Approval** | 24-48 hours | PM Review → Finance Review → Admin Approval | Team |
| **Submission** | 1 hour | PDF Gen → Package → Submit → Log | Bid Manager |
| **Tracking** | Ongoing | Monitor Status → Record Result → Analyze | Admin |

