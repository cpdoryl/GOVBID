"""
Phase 1: RADAR — Tender Discovery via Gemini 1.5 Flash

This module scans tender portals (KPTCL, GeM) for relevant tenders.
Uses Gemini 1.5 Flash (98% cheaper than Sonnet) for high-volume screening.

Usage:
    python radar.py [--mode "manual" | "api"]

    manual: Returns hardcoded sample tenders (for testing)
    api:    Calls Firecrawl + Gemini (requires API keys)
"""

import json
import os
from datetime import datetime, timedelta
from typing import Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


SAMPLE_TENDERS = [
    {
        "id": "KPTCL-2024-001",
        "title": "Supply & Installation of 110kV Power Transformer 100 MVA at Belgaum Substation",
        "tender_value_lakhs": 250,
        "deadline": (datetime.now() + timedelta(days=45)).isoformat(),
        "portal": "KPTCL",
        "keywords_matched": ["110kV", "Transformer", "Supply & Installation"],
        "relevance_score": 0.95,
        "source_url": "https://kptcl.karnataka.gov.in/tender/KPTCL-2024-001",
        "description": "Tender for supply, installation & commissioning of 110kV transformer at Belgaum substation"
    },
    {
        "id": "GEM-2024-456",
        "title": "66kV Substation Switchgear & Control Panel Supply for GeM Portal",
        "tender_value_lakhs": 150,
        "deadline": (datetime.now() + timedelta(days=35)).isoformat(),
        "portal": "GeM",
        "keywords_matched": ["66kV", "Substation", "Switchgear"],
        "relevance_score": 0.88,
        "source_url": "https://gem.gov.in/tender/GEM-2024-456",
        "description": "Complete supply of 66kV switchgear, circuit breakers and control panels"
    },
    {
        "id": "KPTCL-2024-002",
        "title": "Earthing & Cable Work for 33kV Distribution Network",
        "tender_value_lakhs": 80,
        "deadline": (datetime.now() + timedelta(days=20)).isoformat(),
        "portal": "KPTCL",
        "keywords_matched": ["33kV", "Distribution"],
        "relevance_score": 0.72,
        "source_url": "https://kptcl.karnataka.gov.in/tender/KPTCL-2024-002",
        "description": "Earthing work and cable laying for 33kV distribution network"
    },
    {
        "id": "GEM-2024-789",
        "title": "HVDC Circuit Breaker Supply (Residential Building Electrical Work)",
        "tender_value_lakhs": 20,
        "deadline": (datetime.now() + timedelta(days=15)).isoformat(),
        "portal": "GeM",
        "keywords_matched": ["Circuit Breaker"],
        "relevance_score": 0.25,
        "source_url": "https://gem.gov.in/tender/GEM-2024-789",
        "description": "Low-voltage circuit breakers for residential complex electrical wiring (BELOW Vijaya scope)"
    },
]


async def scan_portal_with_firecrawl(portal_url: str, portal_name: str) -> list[dict]:
    """
    Scrape tender portal using Firecrawl API.

    Args:
        portal_url: URL of the tender portal
        portal_name: Name of portal (e.g., "KPTCL", "GeM")

    Returns:
        List of tender data from portal
    """
    try:
        # Note: Firecrawl API integration would go here
        # For now, returning sample data
        logger.info(f"Would scan {portal_name} at {portal_url} with Firecrawl")
        return []
    except Exception as e:
        logger.error(f"Firecrawl error for {portal_name}: {e}")
        return []


async def filter_with_gemini(raw_tenders: list[dict]) -> list[dict]:
    """
    Filter tenders using Gemini 1.5 Flash.

    Gemini scans tender titles/descriptions for keywords:
    - MUST HAVE: 110kV, 66kV, 33kV, Substation, Transformer
    - SHOULD HAVE: EPC, Supply & Installation, Turnkey
    - AVOID: Residential, Maintenance-only, small transformers

    Args:
        raw_tenders: Raw tender data from portal scraping

    Returns:
        Filtered tenders with relevance scores
    """
    try:
        # Note: Google Generative AI integration would go here
        # For MVP, using hardcoded filtering logic
        logger.info(f"Would filter {len(raw_tenders)} tenders with Gemini 1.5 Flash")

        keywords_priority = {
            "must_have": ["110kv", "66kv", "33kv", "transformer", "substation", "circuit breaker"],
            "should_have": ["epc", "supply & installation", "turnkey"],
            "avoid": ["residential", "maintenance", "distribution transformer"]
        }

        filtered = []
        for tender in raw_tenders:
            description = (tender.get("title", "") + " " + tender.get("description", "")).lower()

            # Check must-have keywords
            has_priority = any(kw in description for kw in keywords_priority["must_have"])
            if not has_priority:
                continue

            # Avoid low-scope items
            is_low_scope = any(kw in description for kw in keywords_priority["avoid"])
            if is_low_scope:
                tender["relevance_score"] = 0.25
            else:
                tender["relevance_score"] = 0.85

            filtered.append(tender)

        return filtered

    except Exception as e:
        logger.error(f"Gemini filtering error: {e}")
        return []


def run_discovery(mode: str = "manual") -> dict:
    """
    Run Phase 1: Tender Discovery

    Args:
        mode: "manual" (hardcoded samples) or "api" (real portals)

    Returns:
        Dict with discovered tenders and metadata
    """
    logger.info("=" * 70)
    logger.info("PHASE 1: RADAR (TENDER DISCOVERY)")
    logger.info("=" * 70)

    if mode == "manual":
        logger.info("Mode: MANUAL (using sample tenders for testing)")
        # Use hardcoded samples
        filtered_tenders = [t for t in SAMPLE_TENDERS if t["relevance_score"] > 0.5]

        result = {
            "phase": "discovery",
            "timestamp": datetime.now().isoformat(),
            "mode": "manual",
            "tenders_discovered": len(filtered_tenders),
            "tenders": sorted(filtered_tenders, key=lambda x: x["relevance_score"], reverse=True),
            "model_used": "gemini-1.5-flash",
            "cost_estimate_usd": 0.05,  # Approximate for demo
            "next_step": "Run Phase 2: Eligibility Assessment (gatekeeper.py)"
        }

    else:  # mode == "api"
        logger.info("Mode: API (would scan real portals with Firecrawl + Gemini)")
        logger.warning("Firecrawl API integration not yet configured. Set FIRECRAWL_API_KEY in .env")

        result = {
            "phase": "discovery",
            "timestamp": datetime.now().isoformat(),
            "mode": "api_placeholder",
            "tenders_discovered": 0,
            "tenders": [],
            "error": "Firecrawl API keys not configured"
        }

    # Save results
    output_file = "tenders.json"
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)

    logger.info(f"\n✓ Discovered {result['tenders_discovered']} relevant tenders")
    logger.info(f"✓ Results saved to: {output_file}")
    logger.info(f"\nTop tender:")
    if result['tenders']:
        top = result['tenders'][0]
        logger.info(f"  • {top['title'][:60]}...")
        logger.info(f"  • Value: ₹{top['tender_value_lakhs']} lakhs")
        logger.info(f"  • Relevance: {top['relevance_score']:.0%}")

    logger.info("\n" + "=" * 70)

    return result


if __name__ == "__main__":
    import sys
    import asyncio

    mode = sys.argv[1] if len(sys.argv) > 1 else "manual"
    result = run_discovery(mode)

    # Display summary
    print(f"\nPhase 1 Summary:")
    print(f"  Tenders found: {result['tenders_discovered']}")
    print(f"  Top match: {result['tenders'][0]['id'] if result['tenders'] else 'None'}")
    print(f"  Next: Run gatekeeper.py to assess eligibility")
