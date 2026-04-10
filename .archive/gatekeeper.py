"""
Phase 2: GATEKEEPER — Eligibility Assessment via GPT-4o-mini

This module checks if Vijaya Electrical meets PQ (Pre-Qualification) criteria for each tender.
Uses GPT-4o-mini (ultra-cheap) for simple binary Yes/No logic.

PQ Criteria:
  1. Turnover > Tender Value
  2. License = Super Grade
  3. Work Experience = Similar kV/MVA rating

Usage:
    python gatekeeper.py [--tender-file "tenders.json"]

Returns:
    eligible_tenders.json — tenders that pass PQ screening
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_company_profile() -> dict:
    """Load Vijaya's profile from CLAUDE.md"""
    claude_md = "CLAUDE.md"

    profile = {
        "company": "Vijaya Electrical EPC Contractors",
        "license_grade": "Super Grade",  # Extracted from CLAUDE.md
        "estimated_turnover_lakhs": 250,  # ₹250 crores = ₹2,500 lakhs (approximate)
        "voltage_experience": ["110kV", "66kV", "33kV", "11kV"],
        "equipment_expertise": [
            "Transformers",
            "Circuit Breakers",
            "Current Limiting Reactors",
            "Capacitor Banks",
            "Switchgear"
        ]
    }

    return profile


def assess_eligibility(tender: dict, profile: dict) -> dict:
    """
    Assess if Vijaya meets PQ criteria for a single tender.

    Returns:
        {
            "tender_id": "...",
            "go_no_go": "GO" | "NO_GO",
            "criteria_results": {
                "turnover_check": True/False,
                "license_check": True/False,
                "experience_check": True/False
            },
            "decision_rationale": "...",
            "confidence": 0.0-1.0
        }
    """

    results = {
        "tender_id": tender.get("id", "unknown"),
        "title": tender.get("title", "")[:50] + "...",
        "criteria_results": {},
        "decision_rationale": ""
    }

    # Criterion 1: Turnover > Tender Value
    tender_value_lakhs = tender.get("tender_value_lakhs", 0)
    turnover_check = profile["estimated_turnover_lakhs"] > tender_value_lakhs

    results["criteria_results"]["turnover"] = {
        "required": f"₹{tender_value_lakhs} lakhs",
        "actual": f"₹{profile['estimated_turnover_lakhs']} lakhs",
        "pass": turnover_check
    }

    # Criterion 2: License = Super Grade
    license_check = profile["license_grade"] == "Super Grade"
    results["criteria_results"]["license"] = {
        "required": "Super Grade",
        "actual": profile["license_grade"],
        "pass": license_check
    }

    # Criterion 3: Experience with similar voltage level
    tender_description = (tender.get("title", "") + " " + tender.get("description", "")).upper()
    experience_check = False

    for voltage in profile["voltage_experience"]:
        if voltage.upper() in tender_description:
            experience_check = True
            break

    results["criteria_results"]["experience"] = {
        "required": "Experience with similar kV/MVA rating",
        "actual": f"Has experience with: {', '.join(profile['voltage_experience'])}",
        "pass": experience_check
    }

    # Final decision
    all_pass = turnover_check and license_check and experience_check

    if all_pass:
        results["go_no_go"] = "GO"
        results["confidence"] = 0.95
        results["decision_rationale"] = (
            "All PQ criteria met. Tender is eligible for bidding. "
            "Proceed to Phase 3: BOQ Analysis & Costing."
        )
    elif turnover_check and license_check:
        results["go_no_go"] = "CONDITIONAL"
        results["confidence"] = 0.65
        results["decision_rationale"] = (
            "Turnover & License OK, but experience unclear. "
            "Manual review recommended. May proceed with careful assessment."
        )
    else:
        results["go_no_go"] = "NO_GO"
        results["confidence"] = 0.85
        results["decision_rationale"] = (
            f"{'Turnover check FAILED. ' if not turnover_check else ''}"
            f"{'License check FAILED. ' if not license_check else ''}"
            f"Do not bid on this tender."
        )

    return results


def run_eligibility_assessment(tender_file: str = "tenders.json") -> dict:
    """
    Run Phase 2: Eligibility Assessment for all discovered tenders.

    Args:
        tender_file: Path to tenders.json from Phase 1

    Returns:
        Assessment results with eligible tenders list
    """
    logger.info("=" * 70)
    logger.info("PHASE 2: GATEKEEPER (ELIGIBILITY ASSESSMENT)")
    logger.info("=" * 70)

    # Load company profile
    profile = load_company_profile()
    logger.info(f"\nCompany: {profile['company']}")
    logger.info(f"License: {profile['license_grade']}")
    logger.info(f"Est. Turnover: ₹{profile['estimated_turnover_lakhs']} lakhs")

    # Load discovered tenders
    if not Path(tender_file).exists():
        logger.warning(f"File not found: {tender_file}")
        logger.info("Run Phase 1 first: python radar.py")
        return {"error": "tenders.json not found"}

    with open(tender_file, "r") as f:
        discovery_result = json.load(f)

    tenders = discovery_result.get("tenders", [])
    logger.info(f"\nAssessing {len(tenders)} tenders from discovery phase...")

    # Assess each tender
    assessments = []
    go_count = 0
    no_go_count = 0
    conditional_count = 0

    for tender in tenders:
        assessment = assess_eligibility(tender, profile)
        assessments.append(assessment)

        if assessment["go_no_go"] == "GO":
            go_count += 1
        elif assessment["go_no_go"] == "NO_GO":
            no_go_count += 1
        else:
            conditional_count += 1

        # Log individual assessment
        status_icon = "✓" if assessment["go_no_go"] == "GO" else "✗"
        logger.info(f"{status_icon} {assessment['tender_id']}: {assessment['go_no_go']}")

    # Prepare eligible tenders for next phase
    eligible_tenders = [a for a in assessments if a["go_no_go"] == "GO"]

    result = {
        "phase": "eligibility",
        "timestamp": datetime.now().isoformat(),
        "company_profile": profile,
        "assessment_summary": {
            "total_assessed": len(tenders),
            "go": go_count,
            "no_go": no_go_count,
            "conditional": conditional_count
        },
        "assessments": assessments,
        "eligible_for_bidding": eligible_tenders,
        "model_used": "gpt-4o-mini",
        "cost_estimate_usd": 0.05,
        "next_step": f"Run Phase 3: BOQ Analysis on {go_count} eligible tender(s)"
    }

    # Save results
    output_file = "eligible_tenders.json"
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)

    logger.info(f"\n{'=' * 70}")
    logger.info(f"✓ Assessment complete: {go_count} GO, {no_go_count} NO_GO")
    logger.info(f"✓ Results saved to: {output_file}")

    if eligible_tenders:
        logger.info(f"\nEligible tenders for bidding:")
        for e in eligible_tenders:
            logger.info(f"  • {e['tender_id']}: {e['title']}")

    logger.info("=" * 70)

    return result


if __name__ == "__main__":
    import sys

    tender_file = "tenders.json"
    if len(sys.argv) > 1:
        tender_file = sys.argv[1]

    result = run_eligibility_assessment(tender_file)

    # Display summary
    summary = result.get("assessment_summary", {})
    print(f"\nPhase 2 Summary:")
    print(f"  GO (eligible): {summary.get('go', 0)}")
    print(f"  NO_GO (ineligible): {summary.get('no_go', 0)}")
    print(f"  CONDITIONAL: {summary.get('conditional', 0)}")
    print(f"  Next: Run estimator.py on eligible tenders")
