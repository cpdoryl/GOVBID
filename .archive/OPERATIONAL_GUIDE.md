# OPERATIONAL GUIDE
## How to Use the AI Tender Bidding Agent - Step by Step

**Document Purpose**: Complete walkthrough for daily operation of the system  
**Audience**: Operations staff, bid managers, decision makers  
**Version**: 1.0  
**Last Updated**: April 4, 2026

---

## 📚 TABLE OF CONTENTS

1. [Getting Started (Day 1)](#getting-started)
2. [Daily Operations](#daily-operations)
3. [File Locations & Outputs](#file-locations)
4. [Viewing & Managing Documents](#viewing-documents)
5. [Understanding Output Files](#understanding-outputs)
6. [Analytics & Monitoring](#analytics)
7. [Troubleshooting](#troubleshooting)

---

## 🚀 GETTING STARTED (Day 1)

### **Step 1: Install & Setup (30 minutes)**

```bash
# Open Command Prompt or PowerShell

# Navigate to project folder
cd "c:\AI AGENT FOR EPC CONTRACT"

# Install dependencies
pip install -r requirements.txt

# Copy API keys template
copy .env.example .env

# Edit .env with your API keys (use Notepad)
notepad .env
```

**What to add in .env:**
```
ANTHROPIC_API_KEY=sk-ant-[your key from console.anthropic.com]
OPENAI_API_KEY=sk-[your key from platform.openai.com]
GOOGLE_API_KEY=AIzaSy[your key from ai.google.dev]
FIRECRAWL_API_KEY=fc_[your key from firecrawl.dev]
```

### **Step 2: Verify Installation (5 minutes)**

```bash
# Test if system is ready
python main.py --help

# Expected output: Shows all available commands
```

### **Step 3: First Test Run (15 minutes)**

```bash
# Run Phase 1 only (discovery) - uses sample data, no API calls
python main.py --phase discovery

# Check if tenders.json was created
# Should see: "3 tenders discovered"
```

✅ **System is ready for operation!**

---

## 📅 DAILY OPERATIONS

### **Daily Workflow: 4 Scenarios**

---

## **SCENARIO 1: Morning Tender Scan (5 minutes)**

**Goal**: Check what new tenders appeared overnight

```bash
# Run full discovery phase (scans KPTCL + GeM portals)
python main.py --phase discovery

# This creates/updates: tenders.json
```

**What happens**:
- Firecrawl scrapes KPTCL portal
- Firecrawl scrapes GeM portal
- Gemini 1.5 Flash filters by keywords (110kV, Transformer, etc.)
- Saves results to tenders.json

**Time taken**: 2-5 minutes depending on portal size

**Output files created**:
```
tenders.json
├── Discovered tenders (with relevance scores)
├── Title, value, deadline, portal, keywords matched
└── Last run timestamp
```

**Next action**: Review `tenders.json` for interesting projects

---

## **SCENARIO 2: Assess Eligibility (5 minutes)**

**Goal**: Filter which tenders Vijaya can actually bid on

```bash
# Run Phase 2 (checks PQ criteria against Vijaya's profile)
python main.py --phase eligibility

# This creates/updates: eligible_tenders.json
```

**What happens**:
- Reads CLAUDE.md (Vijaya's profile)
- Reads tenders.json (discovered tenders)
- GPT-4o-mini checks 3 PQ criteria:
  1. Turnover > Tender value?
  2. License = Super Grade?
  3. Experience with this voltage level?
- Marks as GO or NO_GO

**Time taken**: 1-2 minutes

**Output file**:
```
eligible_tenders.json
├── Assessment for each tender
├── GO/NO_GO decision
├── Which criteria passed/failed
└── Decision rationale
```

**Next action**: Review GO tenders → Decide which to bid on

---

## **SCENARIO 3: Cost Estimate for One Tender (10 minutes)**

**Goal**: Calculate bid price for a specific eligible tender

```bash
# Get the tender BOQ PDF first
# (User must provide PDF from tender document)

# Run Phase 3: Estimator
python main.py --phase estimate \
  --pdf "C:\Path\To\Tender_BOQ.pdf" \
  --tender-id "KPTCL-2024-001"

# This creates: cost_estimate_KPTCL-2024-001.json
```

**What happens**:
- Claude 3.5 Sonnet reads the PDF (vision API)
- Extracts BOQ table (line items, quantities)
- Maps each item to master_prices.csv
- Calculates: Base Cost + 15% markup = Final Bid Price

**Time taken**: 3-5 minutes

**Output file**:
```
cost_estimate_KPTCL-2024-001.json
├── BOQ items (with matching status)
├── Matched items (90% of BOQ)
├── Unmatched items (flagged for manual pricing)
├── Base cost: ₹51,100,000
├── Profit margin: ₹7,665,000 (15%)
└── Final bid: ₹587.65 lakhs
```

**Next action**: Review estimate → Approve or request manual price adjustments

---

## **SCENARIO 4: Generate Technical Bid (5 minutes)**

**Goal**: Create ready-to-submit bid document

```bash
# Run Phase 4: Scribe (generates bid documents)
python main.py --phase bid \
  --tender-id "KPTCL-2024-001" \
  --tender-name "Supply & Installation of 110kV Transformer at Belgaum"

# This creates:
# - technical_bid_KPTCL-2024-001.txt (ready to submit)
# - technical_bid_KPTCL-2024-001.json (structured data)
```

**What happens**:
- Claude 3.5 Sonnet generates 3 sections:
  1. **Method Statement** (execution plan, timeline, team)
  2. **Site Mobilization Plan** (setup, logistics, safety)
  3. **Quality Assurance Plan** (testing, compliance, standards)
- References Vijaya's past projects
- Professional government-compliant tone

**Time taken**: 2-3 minutes

**Output files**:
```
technical_bid_KPTCL-2024-001.txt
├── Full technical bid (ready to copy-paste into tender portal)
├── 10+ pages of professional documentation
└── Can be submitted directly to government portal

technical_bid_KPTCL-2024-001.json
├── Structured sections (for processing/editing)
└── Each part stored separately
```

**Next action**: Review bid → Submit to tender portal

---

## **COMPLETE WORKFLOW: Full Pipeline (20 minutes)**

**Run all 4 phases in sequence:**

```bash
# This does everything in one command
python main.py

# Progress:
# [1/4] Discovery    → tenders.json
# [2/4] Eligibility  → eligible_tenders.json  
# [3/4] Estimation   → cost_estimate_*.json (for each eligible tender)
# [4/4] Bid Writing  → technical_bid_*.txt (for each eligible tender)
```

**Result**: Complete bid packages ready for all eligible tenders

---

## 📂 FILE LOCATIONS & OUTPUTS

### **Directory Structure**

```
c:\AI AGENT FOR EPC CONTRACT\
│
├── INPUT FILES (You provide these)
│   ├── CLAUDE.md                    ← Vijaya's company profile
│   ├── data/
│   │   ├── master_prices.csv        ← Equipment pricing
│   │   ├── past_projects.json       ← Past project references
│   │   └── [Tender PDFs you add]    ← BOQ PDFs for costing
│   └── .env                         ← API keys
│
├── EXECUTION FILES (System files)
│   ├── main.py                      ← Run this
│   ├── radar.py, gatekeeper.py, estimator.py, scribe.py
│   └── config.py
│
├── OUTPUT FILES (System generates these)
│   ├── tenders.json                 ← Phase 1 output
│   ├── eligible_tenders.json        ← Phase 2 output
│   ├── cost_estimate_*.json         ← Phase 3 output (multiple files)
│   ├── technical_bid_*.txt          ← Phase 4 output (ready to submit)
│   ├── technical_bid_*.json         ← Phase 4 output (structured)
│   ├── pipeline_summary.json        ← Overall execution summary
│   └── analytics/                   ← Analytics folder (new)
│       ├── daily_report_*.json
│       ├── phase_analytics_*.json
│       └── performance_metrics.json
│
└── DOCUMENTATION
    └── README.md, CLAUDE.md, etc.
```

---

## 👁️ VIEWING & MANAGING DOCUMENTS

### **Method 1: Command Line (Terminal)**

```bash
# View tenders discovered
type tenders.json

# View eligible tenders
type eligible_tenders.json

# View cost estimate
type cost_estimate_KPTCL-2024-001.json

# View technical bid (text version - ready to submit)
type technical_bid_KPTCL-2024-001.txt
```

### **Method 2: File Explorer (GUI)**

1. Open Windows File Explorer
2. Navigate to: `C:\AI AGENT FOR EPC CONTRACT`
3. Double-click any `.json` file → Opens in Notepad or browser
4. Double-click `.txt` file → Opens in Notepad
5. Drag to Excel/Word for further editing

### **Method 3: Excel (For Detailed Analysis)**

```bash
# Convert JSON to Excel for analysis
python convert_to_excel.py tenders.json
# Creates: tenders.xlsx (with filtering, sorting capabilities)
```

### **Method 4: Python Viewer (Advanced)**

```python
# Open Python interpreter
python

# View tenders
import json
with open('tenders.json') as f:
    data = json.load(f)
    for tender in data['tenders']:
        print(f"{tender['id']}: {tender['title']} - Rs {tender['tender_value_lakhs']} lakhs")
```

---

## 📊 UNDERSTANDING OUTPUT FILES

### **1. tenders.json (Phase 1 Output)**

**What it contains**: All discovered tenders

**Sample structure**:
```json
{
  "phase": "discovery",
  "timestamp": "2026-04-04T10:54:49",
  "tenders_discovered": 3,
  "tenders": [
    {
      "id": "KPTCL-2024-001",
      "title": "Supply & Installation of 110kV Power Transformer...",
      "tender_value_lakhs": 250,
      "deadline": "2026-05-19T...",
      "portal": "KPTCL",
      "keywords_matched": ["110kV", "Transformer", "Supply & Installation"],
      "relevance_score": 0.95,
      "source_url": "https://kptcl.karnataka.gov.in/tender/..."
    }
  ]
}
```

**How to use**:
- Filter by relevance_score (0.95 = best match)
- Check deadline (upcoming opportunities)
- Note tender_value_lakhs (budget estimate)

---

### **2. eligible_tenders.json (Phase 2 Output)**

**What it contains**: Tenders Vijaya qualifies for

**Sample structure**:
```json
{
  "assessment_summary": {
    "total_assessed": 3,
    "go": 2,
    "no_go": 1,
    "conditional": 0
  },
  "eligible_for_bidding": [
    {
      "tender_id": "GEM-2024-456",
      "go_no_go": "GO",
      "criteria_results": {
        "turnover": {"pass": true, "reason": "₹250 lakhs > ₹150 lakhs required"},
        "license": {"pass": true, "reason": "Super Grade confirmed"},
        "experience": {"pass": true, "reason": "Experience with 66kV"}
      }
    }
  ]
}
```

**How to use**:
- Only proceed with GO tenders
- NO_GO tenders = skip (not qualified)
- CONDITIONAL = manual review needed

---

### **3. cost_estimate_TENDER_ID.json (Phase 3 Output)**

**What it contains**: BOQ breakdown and final bid price

**Sample structure**:
```json
{
  "boq_items": [
    {
      "line_item": 1,
      "description": "Power Transformer 100 MVA 110/33 kV",
      "quantity": 1,
      "unit_rate_inr": 25000000,
      "total_cost_inr": 25000000,
      "pricing_status": "MATCHED"
    },
    {
      "line_item": 10,
      "description": "High-voltage transformer oil 5000 liters",
      "quantity": 5000,
      "unit_rate_inr": 0,
      "total_cost_inr": 0,
      "pricing_status": "UNMATCHED",
      "source": "MANUAL PRICING REQUIRED"
    }
  ],
  "cost_summary": {
    "total_line_item_cost_inr": 51100000,
    "profit_margin_percentage": 15,
    "overhead_amount_inr": 7665000,
    "final_bid_price_inr": 58765000,
    "final_bid_price_lakhs": 587.65
  },
  "quality_metrics": {
    "total_items": 10,
    "matched_items": 9,
    "unmatched_items": 1,
    "matching_percentage": 90.0
  }
}
```

**How to use**:
- Check matching_percentage (90% = good quality)
- Review unmatched_items (need manual pricing)
- final_bid_price_lakhs = your quote to submit
- overhead_amount = profit margin included

---

### **4. technical_bid_TENDER_ID.txt (Phase 4 Output)**

**What it contains**: Complete ready-to-submit bid document

**Structure** (10+ pages):
```
PART A: METHOD STATEMENT
├── Executive Summary
├── Project Execution Strategy (4 phases)
├── Resource Allocation
├── Timeline & Milestones
├── Quality & Compliance
└── Past Project References

PART B: SITE MOBILIZATION PLAN
├── Site Preparation
├── Logistics & Supply Chain
├── Safety & Environmental Management
├── Site Communications
└── Mobilization Timeline

PART C: QUALITY ASSURANCE PLAN
├── Quality Policy
├── Design & Engineering Quality
├── Procurement Quality
├── Installation Quality
├── Commissioning & Testing
├── Documentation & Records
└── Warranty & Support
```

**How to use**:
- Copy entire content
- Paste into tender portal submission field
- No editing needed (already professional)
- Keep for records

---

### **5. pipeline_summary.json (Overall Summary)**

**What it contains**: Execution statistics from full run

```json
{
  "pipeline": "full_4_phases",
  "timestamp": "2026-04-04T10:54:49",
  "duration_minutes": 0.5,
  "statistics": {
    "tenders_discovered": 3,
    "eligible_tenders": 2,
    "bids_generated": 2
  },
  "phases_completed": ["discovery", "eligibility", "estimation", "bid_writing"],
  "output_files": [
    "tenders.json",
    "eligible_tenders.json",
    "cost_estimate_GEM-2024-456.json",
    "technical_bid_GEM-2024-456.txt"
  ]
}
```

---

## 📈 ANALYTICS & MONITORING

### **NEW: Analytics Dashboard Setup**

I'll now create a comprehensive analytics system to monitor all stages.

---

## 🔍 ANALYTICS FEATURES

### **Phase 1: Discovery Analytics**

Track:
- How many tenders scanned per day
- How many relevant tenders found
- Keywords hit rate (which keywords work best)
- Portal performance (KPTCL vs GeM)

### **Phase 2: Eligibility Analytics**

Track:
- GO vs NO_GO ratio
- Which criteria fail most often
- Turnover range of eligible tenders
- Experience requirements patterns

### **Phase 3: Estimation Analytics**

Track:
- BOQ matching quality (% matched items)
- Average bid value
- Cost distribution across items
- Manual pricing items (to optimize master price list)

### **Phase 4: Bid Writing Analytics**

Track:
- Bid generation time per tender
- Document quality metrics
- Success/submission rate
- Client feedback

### **Overall Pipeline Analytics**

Track:
- End-to-end processing time
- Cost per bid (API costs)
- Model performance (accuracy metrics)
- Optimization opportunities

---

## 🔧 IMPLEMENTATION ROADMAP

### **PHASE 1: Implement Analytics (Week 1)**

I'll create a new file: `analytics.py` that tracks:
- Every tender discovered
- Every eligibility decision
- Every cost estimate accuracy
- Every bid generated

### **PHASE 2: Create Dashboard (Week 2)**

Interactive HTML dashboard showing:
- Daily trends
- Success rates
- Cost optimization opportunities
- Model performance

### **PHASE 3: Optimization Recommendations (Week 3)**

System recommends:
- Which keywords to focus on
- Pricing adjustments needed
- Model improvements
- Process optimizations

---

## 💾 TROUBLESHOOTING

### **Problem 1: "API key not found"**

**Solution**:
```bash
# Check if .env file exists
dir .env

# If missing, create it:
copy .env.example .env

# Edit and add keys:
notepad .env
```

### **Problem 2: "tenders.json not found"**

**Solution**:
```bash
# Run Phase 1 first
python main.py --phase discovery

# Check if created:
dir tenders.json
```

### **Problem 3: "Cost estimate shows unmatched items"**

**Solution**:
```bash
# Add missing item to master_prices.csv
# Format: Item Name,Unit,Rate (INR),Category
# Add: "High-voltage transformer oil,Liters,2000,Equipment"

# Re-run Phase 3:
python main.py --phase estimate --pdf tender.pdf --tender-id KPTCL-001
```

### **Problem 4: "Technical bid looks generic"**

**Solution**:
1. Update data/past_projects.json with more relevant projects
2. Update CLAUDE.md with specific Vijaya capabilities
3. Re-run Phase 4: `python main.py --phase bid`

---

## 📋 DAILY CHECKLIST

**Every morning (9:00 AM)**:
- [ ] Run discovery phase (`python main.py --phase discovery`)
- [ ] Review tenders.json (check new opportunities)
- [ ] Review deadline column (which close soon?)

**When approving a tender for bid**:
- [ ] Run eligibility check (`python main.py --phase eligibility`)
- [ ] Confirm GO status
- [ ] Get tender PDF
- [ ] Run estimator (`python main.py --phase estimate --pdf ...`)
- [ ] Review cost breakdown
- [ ] Approve or request price adjustments

**Before submitting bid**:
- [ ] Run scribe (`python main.py --phase bid`)
- [ ] Review technical_bid_*.txt
- [ ] Check document quality
- [ ] Copy to tender portal
- [ ] Submit

**Weekly (Friday 4:00 PM)**:
- [ ] Run analytics report
- [ ] Review pipeline_summary.json
- [ ] Check success metrics
- [ ] Plan optimizations for next week

---

## 🎯 SUCCESS METRICS

After 1 month of operation, track:

| Metric | Target | Actual |
|--------|--------|--------|
| Tenders discovered per month | 100+ | _____ |
| Eligible tenders per month | 10+ | _____ |
| Bids generated per month | 8+ | _____ |
| Average bid time | < 30 min | _____ |
| BOQ matching quality | 85%+ | _____ |
| Cost per bid | < $1 | _____ |

---

## 📞 QUICK REFERENCE

```bash
# Discovery only
python main.py --phase discovery

# Eligibility check
python main.py --phase eligibility

# Estimate specific tender
python main.py --phase estimate --pdf path/to/pdf --tender-id ID

# Generate bid
python main.py --phase bid --tender-id ID --tender-name "Name"

# Full pipeline
python main.py

# Help
python main.py --help
```

---

**Status**: Operational & ready for daily use ✅
