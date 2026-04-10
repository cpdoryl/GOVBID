# QUICK REFERENCE CARD
## AI Tender Bidding Agent - All You Need to Know

**Print this page and keep it handy!**

---

## 🚀 QUICK START (Copy-Paste Commands)

```bash
# Initial setup (one time)
cd "c:\AI AGENT FOR EPC CONTRACT"
pip install -r requirements.txt
copy .env.example .env
notepad .env  # Add your API keys

# Daily operations
python main.py                                    # Run everything
python main.py --phase discovery                 # Scan tenders
python main.py --phase eligibility               # Check eligibility
python main.py --phase estimate --pdf X.pdf --tender-id ID  # Cost estimate
python main.py --phase bid --tender-id ID --tender-name "Name"  # Generate bid

# Analytics
python analytics.py --full                       # Full analysis + recommendations
```

---

## 📁 OUTPUT FILES LOCATION

All files are in: `c:\AI AGENT FOR EPC CONTRACT\`

| File | What It Is | What To Do |
|------|-----------|-----------|
| `tenders.json` | Discovered tenders | Review in Excel, copy/paste to tenders list |
| `eligible_tenders.json` | Eligible tenders (GO) | Decide which to bid on |
| `cost_estimate_[ID].json` | Final bid price | Use value in bid document |
| `technical_bid_[ID].txt` | **Ready-to-submit bid** | Copy-paste to tender portal |
| `analytics/*.json` | Performance metrics | Review for optimization ideas |

---

## ⏱️ TYPICAL TIMELINE PER TENDER

| Phase | Time | Output |
|-------|------|--------|
| 1. Discovery | 2-5 min | tenders.json (10-100 tenders) |
| 2. Eligibility | 1-2 min | eligible_tenders.json (GO/NO_GO) |
| 3. Estimation | 5-10 min | cost_estimate_[ID].json (bid price) |
| 4. Bid Writing | 5 min | technical_bid_[ID].txt (ready to submit) |
| **TOTAL** | **15-30 min** | **Complete bid package** |

---

## 🎯 OPERATIONAL WORKFLOW

### **Every Morning (5 minutes)**
```
1. python main.py --phase discovery
2. Open tenders.json
3. Review new opportunities
4. Note interesting tenders
```

### **When Decision Made to Bid (20 minutes)**
```
1. Get tender BOQ PDF
2. python main.py --phase eligibility
3. Check if GO status
4. python main.py --phase estimate --pdf pdf.pdf --tender-id ID
5. Review cost estimate
6. python main.py --phase bid --tender-id ID --tender-name "Name"
7. Copy technical_bid_*.txt to tender portal
8. Submit!
```

### **Every Friday (15 minutes)**
```
1. python analytics.py --full
2. Review metrics
3. Check recommendations
4. Plan improvements
5. Update master prices if needed
```

---

## 📊 KEY METRICS AT A GLANCE

```
DISCOVERY PERFORMANCE
├─ Tenders found per day: _____ (Target: 100+)
├─ High relevance tenders: _____ (Target: 50%+)
└─ Average tender value: ₹_____ lakhs (Target: ₹500L+)

ELIGIBILITY PERFORMANCE
├─ GO percentage: ____% (Target: 40%+)
├─ Total assessed: _____ 
└─ Why tenders fail: Turnover__% | License__% | Experience__%

ESTIMATION PERFORMANCE
├─ BOQ matching: ____% (Target: 90%+)
├─ Average bid value: ₹_____ lakhs
└─ Unmatched items: _____ (Action: Update master prices)

BID GENERATION PERFORMANCE
├─ Bids generated/month: _____ (Target: 8+)
├─ Time per bid: _____ minutes (Target: <30 min)
└─ Documents complete: Yes/No
```

---

## 🔧 TROUBLESHOOTING QUICK FIXES

| Problem | Quick Fix |
|---------|-----------|
| "API key not found" | `notepad .env` → Add your keys |
| "No tenders found" | Check Firecrawl key, or use sample mode |
| "All tenders NO_GO" | Update CLAUDE.md (turnover too low?) |
| "90% items unmatched" | Add items to master_prices.csv |
| "Bid looks generic" | Update past_projects.json with real projects |
| "Can't find output file" | Check: `c:\AI AGENT FOR EPC CONTRACT\` |

---

## 💡 OPTIMIZATION CHECKLIST

**Weekly**:
- [ ] Review matching percentage (target 90%+)
- [ ] Review GO rate (target 40%+)
- [ ] Update master prices with new quotes
- [ ] Add any new past projects

**Monthly**:
- [ ] Calculate ROI (savings vs. API cost)
- [ ] Review analytics recommendations
- [ ] Plan Q-next improvements
- [ ] Archive old output files

**Quarterly**:
- [ ] Review entire master price list
- [ ] Update CLAUDE.md with new capabilities
- [ ] Consider enabling new portals
- [ ] Plan strategic improvements

---

## 📈 SUCCESS INDICATORS (After 1 Month)

✅ Discovery: 100+ tenders/month  
✅ Eligibility: 40%+ GO rate  
✅ Estimation: 90%+ matching quality  
✅ Bidding: 8+ professional bids/month  
✅ Cost: <$100 API spending  
✅ Time: 20-30 min/tender (vs days manually)  
✅ ROI: ₹4L+/month savings  

---

## 📂 FILE ORGANIZATION

Keep these organized:

```
c:\AI AGENT FOR EPC CONTRACT\
├── tenders.json (latest) ← Review daily
├── eligible_tenders.json (latest) ← Decision point
├── cost_estimate_*.json (archive by date)
├── technical_bid_*.txt (copy to portal, archive)
├── analytics/ (keep last 30 days)
└── data/
    ├── master_prices.csv (update 3x/year)
    ├── past_projects.json (update as projects complete)
    └── CLAUDE.md (update quarterly)
```

---

## 🎓 LEARNING RESOURCES

**Read these in order**:
1. **README.md** (architecture overview - 15 min)
2. **OPERATIONAL_GUIDE.md** (how to use - 30 min)
3. **OUTPUT_MANAGEMENT_GUIDE.md** (view & optimize - 20 min)
4. **LETTER_TO_VIJAYA_ELECTRICAL.md** (business case - 10 min)

---

## 📞 GET HELP

**For errors**:
- Check terminal output (it explains what went wrong)
- Review OPERATIONAL_GUIDE.md troubleshooting section
- Check API keys in .env
- Verify files exist in correct location

**For optimization**:
- Run `python analytics.py --full`
- Read optimization recommendations
- Follow action items listed

**For technical questions**:
- Check README.md for system architecture
- Review docstrings in Python files
- Check CLAUDE.md for configuration

---

## 💾 BACKUP & ARCHIVING

**Weekly backup** (Friday):
```bash
# Compress all current outputs
tar -czf backups/backup_2026-04-04.tar.gz *.json *.txt

# Or manually: Copy current files to backup folder
```

**Archive old files** (monthly):
```bash
# Keep only last 30 days of analytics
del analytics\phase*_202603*.json

# Keep cost estimates by tender
move cost_estimate_* archives\2026-04\
```

---

## 🚨 CRITICAL CHECKLISTS

### Before First Run
- [ ] Python 3.8+ installed
- [ ] pip install -r requirements.txt (done)
- [ ] .env file created and filled
- [ ] API keys are valid (test if possible)

### Before Running Discovery
- [ ] .env has FIRECRAWL_API_KEY (or accept sample mode)
- [ ] Enough disk space (few MB per day)
- [ ] Stable internet connection

### Before Submitting Bid
- [ ] technical_bid_*.txt is readable
- [ ] All 3 sections present (Method, Mobilization, QA)
- [ ] Tender portal format requirement met
- [ ] Final bid price from cost_estimate_*.json is included
- [ ] Company name spelled correctly
- [ ] Contact information up to date

---

## 📊 DASHBOARD VIEW (Terminal Output Example)

When you run `python main.py`, you'll see:

```
================================================================================
                  VIJAYA EPC OPTIMIZER — TENDER BIDDING AGENT
================================================================================

  Phase 1: RADAR (Discovery)        -> Gemini 1.5 Flash (Ultra-low cost)
  Phase 2: GATEKEEPER (Eligibility) -> GPT-4o-mini (Ultra-low cost)
  Phase 3: ESTIMATOR (BOQ Costing)  -> Claude 3.5 Sonnet (Critical accuracy)
  Phase 4: SCRIBE (Bid Writing)     -> Claude 3.5 Sonnet (Critical quality)

================================================================================

[PHASE 1/4] RADAR — Tender Discovery
✓ Discovered 3 relevant tenders
✓ Results saved to: tenders.json

Top tender:
  • Supply & Installation of 110kV Power Transformer...
  • Value: ₹250 lakhs
  • Relevance: 95%

[PHASE 2/4] GATEKEEPER — Eligibility Assessment
✓ Assessment complete: 2 GO, 1 NO_GO
✓ Results saved to: eligible_tenders.json

Eligible tenders:
  • GEM-2024-456: 66kV Substation Switchgear...
  • KPTCL-2024-002: Earthing & Cable Work...

[PHASE 3/4] ESTIMATOR — BOQ Extraction & Costing
✓ Estimate saved to: cost_estimate_GEM-2024-456.json
  Final Bid Price: ₹587.65 lakhs

[PHASE 4/4] SCRIBE — Technical Bid Writing
✓ Technical bid saved to: technical_bid_GEM-2024-456.txt
✓ Ready to submit!

================================================================================
PIPELINE COMPLETE
Time elapsed: 0.5 minutes
Tenders discovered: 3
Eligible for bidding: 2
Bids generated: 2
================================================================================
```

---

## 🎯 MONTHLY PROGRESS TRACKER

**Month**: April 2026

| Week | Tenders | Eligible | Bids | Quality | Notes |
|------|---------|----------|------|---------|-------|
| W1 (1-7) | _____ | _____ | _____ | ____% | |
| W2 (8-14) | _____ | _____ | _____ | ____% | |
| W3 (15-21) | _____ | _____ | _____ | ____% | |
| W4 (22-30) | _____ | _____ | _____ | ____% | |
| **TOTAL** | **___** | **___** | **___** | **__%** | |

**Comparison to Previous Month**: ↑ or ↓ by ____%

---

## ✨ PRO TIPS

1. **Batch processing**: Run discovery in morning, eligibility mid-day, estimation/bid for specific tenders
2. **Template usage**: Copy technical_bid_*.txt as template, customize for next tender
3. **Price list**: Update master_prices.csv in bulk (quarterly) with new market data
4. **Automation**: Schedule discovery with Windows Task Scheduler to run daily at 6 AM
5. **Backup**: Keep weekly backups of all outputs and master data files
6. **Analytics**: Run monthly analytics to validate improvements are working

---

## 📋 TEMPLATE: Weekly Status Email

```
SUBJECT: Weekly Tender Bidding Report [Week of MM/DD]

DISCOVERY
- Tenders scanned: ___
- High relevance: ___
- Average value: ₹___ lakhs

ELIGIBILITY  
- Total assessed: ___
- Eligible (GO): ___ (___%)
- Top opportunity: [tender name]

BIDDING
- Estimates created: ___
- Bids submitted: ___
- Avg bid value: ₹___ lakhs

OPTIMIZATION
- Matching quality: ___%
- Recommended action: [from analytics]
- Expected impact: [time/cost savings]

---
Next week actions: [3-4 items]
```

---

## 🎓 ESTIMATED LEARNING TIME

- **Read this card**: 5 minutes ✅
- **Run first discovery**: 5 minutes ✅
- **Create first estimate**: 10 minutes ✅
- **Generate first bid**: 5 minutes ✅
- **Full understanding**: 2-3 days of daily use

**Mastery**: 2-4 weeks with daily practice

---

## ✅ YOU'RE READY!

```bash
cd "c:\AI AGENT FOR EPC CONTRACT"
python main.py
# → Sit back and watch the magic happen!
```

---

**Keep this card handy. Update it as you learn more about your specific use cases.**

**Version**: 1.0 | **Last Updated**: April 4, 2026 | **Status**: Production Ready ✅
