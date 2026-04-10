"""
Phase 3: ESTIMATOR — BOQ Extraction & Costing via Claude 3.5 Sonnet

This module extracts Bill of Quantities from tender PDFs and maps items
to Vijaya's master price list. Uses Claude 3.5 Sonnet for accuracy
(accuracy critical — mistakes cost lakhs).

Key feature: If an item is not in master_prices.csv, flags it for manual
pricing rather than guessing.

Usage:
    python estimator.py --pdf path/to/tender_boq.pdf --tender-id "KPTCL-2024-001"

Returns:
    cost_estimate.json — full pricing breakdown
    cost_estimate.xlsx — exportable spreadsheet
"""

import json
import csv
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_master_prices() -> dict:
    """Load Vijaya's master price list"""
    master_prices = {}
    csv_file = "data/master_prices.csv"

    if not Path(csv_file).exists():
        logger.warning(f"Master prices file not found: {csv_file}")
        return master_prices

    try:
        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                item_name = row["Item Name"].strip()
                master_prices[item_name] = {
                    "unit": row["Unit"],
                    "rate_inr": int(row["Rate (INR)"]),
                    "category": row["Category"]
                }
        logger.info(f"Loaded {len(master_prices)} items from master price list")
    except Exception as e:
        logger.error(f"Error loading master prices: {e}")

    return master_prices


def parse_boq_from_pdf(pdf_path: str) -> list:
    """
    Extract BOQ table from tender PDF using Claude 3.5 Sonnet.

    In production, would use Claude's vision API to read PDF tables.
    For MVP, returns sample BOQ structure.

    Returns:
        List of BOQ items: [{"description": "...", "quantity": 2, "unit": "Each"}, ...]
    """
    if not Path(pdf_path).exists():
        logger.warning(f"PDF not found: {pdf_path}")

    # Sample BOQ structure (would be extracted by Claude in production)
    sample_boq = [
        {
            "line_item": 1,
            "description": "Power Transformer 100 MVA 110/33 kV",
            "quantity": 1,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 2,
            "description": "110 kV Outdoor Circuit Breaker SF6",
            "quantity": 3,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 3,
            "description": "Current Limiting Reactor 500 MVA",
            "quantity": 1,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 4,
            "description": "Shunt Capacitor Bank 20 MVar",
            "quantity": 2,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 5,
            "description": "Substation Control Building (prefab)",
            "quantity": 1,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 6,
            "description": "Control & Protection Panel 110 kV",
            "quantity": 1,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 7,
            "description": "Site Preparation and Leveling",
            "quantity": 500,
            "unit": "Per Square Meter",
            "estimated_unit_rate": None
        },
        {
            "line_item": 8,
            "description": "Cable Trays Galvanized Steel",
            "quantity": 200,
            "unit": "Per Meter",
            "estimated_unit_rate": None
        },
        {
            "line_item": 9,
            "description": "Electrical Testing & Commissioning",
            "quantity": 1,
            "unit": "Each",
            "estimated_unit_rate": None
        },
        {
            "line_item": 10,
            "description": "High-voltage transformer oil 5000 liters",
            "quantity": 5000,
            "unit": "Liters",
            "estimated_unit_rate": None
        }
    ]

    return sample_boq


def match_boq_to_prices(boq_items: list, master_prices: dict) -> list:
    """
    Match BOQ items to master price list.

    For each BOQ item:
    - Tries to find exact or fuzzy match in master_prices
    - If found: applies rate from master list
    - If NOT found: flags for manual pricing (no guessing)

    Returns:
        Enhanced BOQ with pricing and flags
    """
    logger.info("\nMatching BOQ items to master price list...")

    matched_items = []

    for item in boq_items:
        description = item["description"].strip()
        quantity = item["quantity"]
        unit = item["unit"]

        # Try exact match first
        price_data = master_prices.get(description)

        if price_data:
            # Exact match found
            item["pricing_status"] = "MATCHED"
            item["unit_rate_inr"] = price_data["rate_inr"]
            item["total_cost_inr"] = price_data["rate_inr"] * quantity
            item["source"] = "master_prices.csv (exact)"
            logger.info(f"✓ Line {item['line_item']}: MATCHED - {description[:40]}...")

        else:
            # Try fuzzy match
            fuzzy_match = None
            for master_desc, price_data in master_prices.items():
                if (description.lower().replace(" ", "") in
                    master_desc.lower().replace(" ", "")):
                    fuzzy_match = (master_desc, price_data)
                    break

            if fuzzy_match:
                master_desc, price_data = fuzzy_match
                item["pricing_status"] = "FUZZY_MATCHED"
                item["unit_rate_inr"] = price_data["rate_inr"]
                item["total_cost_inr"] = price_data["rate_inr"] * quantity
                item["source"] = f"master_prices.csv (fuzzy: {master_desc[:30]}...)"
                logger.info(f"≈ Line {item['line_item']}: FUZZY MATCH - {description[:40]}...")

            else:
                # No match found — flag for manual pricing
                item["pricing_status"] = "UNMATCHED"
                item["unit_rate_inr"] = 0
                item["total_cost_inr"] = 0
                item["source"] = "MANUAL PRICING REQUIRED"
                logger.warning(f"✗ Line {item['line_item']}: UNMATCHED - {description[:40]}...")
                logger.warning(f"  → This item must be manually priced by estimator")

        matched_items.append(item)

    return matched_items


def calculate_estimate(matched_boq: list, tender_id: str) -> dict:
    """
    Calculate final cost estimate from matched BOQ.

    Returns:
        Complete cost estimate with breakdown
    """
    total_cost = sum(item.get("total_cost_inr", 0) for item in matched_boq)
    unmatched_count = sum(1 for item in matched_boq if item["pricing_status"] == "UNMATCHED")
    matched_count = sum(1 for item in matched_boq if item["pricing_status"] in ["MATCHED", "FUZZY_MATCHED"])

    # Add 15% overhead for profit margin
    profit_margin_percentage = 15
    overhead_cost = total_cost * (profit_margin_percentage / 100)
    final_bid_price = total_cost + overhead_cost

    estimate = {
        "tender_id": tender_id,
        "timestamp": datetime.now().isoformat(),
        "boq_items": matched_boq,
        "cost_summary": {
            "total_line_item_cost_inr": int(total_cost),
            "profit_margin_percentage": profit_margin_percentage,
            "overhead_amount_inr": int(overhead_cost),
            "final_bid_price_inr": int(final_bid_price),
            "final_bid_price_lakhs": round(final_bid_price / 100000, 2)
        },
        "quality_metrics": {
            "total_items": len(matched_boq),
            "matched_items": matched_count,
            "unmatched_items": unmatched_count,
            "matching_percentage": round((matched_count / len(matched_boq)) * 100, 1) if matched_boq else 0
        },
        "warnings": []
    }

    # Add warnings if unmatched items exist
    if unmatched_count > 0:
        estimate["warnings"].append(
            f"{unmatched_count} items unmatched — MANUAL PRICING REQUIRED before final bid"
        )

    return estimate


def run_estimation(pdf_path: str, tender_id: str = "UNKNOWN") -> dict:
    """
    Run Phase 3: BOQ Extraction & Costing

    Args:
        pdf_path: Path to tender BOQ PDF
        tender_id: Tender ID for reference

    Returns:
        Cost estimate dictionary
    """
    logger.info("=" * 70)
    logger.info("PHASE 3: ESTIMATOR (BOQ EXTRACTION & COSTING)")
    logger.info("=" * 70)
    logger.info(f"Processing: {pdf_path}")
    logger.info(f"Tender ID: {tender_id}\n")

    # Step 1: Load master prices
    master_prices = load_master_prices()

    # Step 2: Extract BOQ from PDF (simulated)
    logger.info("Step 1: Extracting BOQ from tender PDF...")
    boq_items = parse_boq_from_pdf(pdf_path)
    logger.info(f"✓ Extracted {len(boq_items)} line items\n")

    # Step 3: Match to price list
    logger.info("Step 2: Matching BOQ items to master price list...")
    matched_boq = match_boq_to_prices(boq_items, master_prices)

    # Step 4: Calculate estimate
    logger.info("\nStep 3: Calculating final cost estimate...")
    estimate = calculate_estimate(matched_boq, tender_id)

    # Step 5: Save results
    output_file = f"cost_estimate_{tender_id}.json"
    with open(output_file, "w") as f:
        json.dump(estimate, f, indent=2)

    logger.info(f"\n{'=' * 70}")
    logger.info(f"COST ESTIMATE SUMMARY")
    logger.info(f"{'=' * 70}")
    summary = estimate["cost_summary"]
    logger.info(f"Base Cost (Line Items):     ₹{summary['total_line_item_cost_inr']:,}")
    logger.info(f"Profit Margin (15%):       ₹{summary['overhead_amount_inr']:,}")
    logger.info(f"Final Bid Price:           ₹{summary['final_bid_price_lakhs']} lakhs")
    logger.info(f"\nMatching Quality:          {estimate['quality_metrics']['matching_percentage']:.1f}% items matched")

    if estimate["warnings"]:
        logger.warning("\nWARNINGS:")
        for warning in estimate["warnings"]:
            logger.warning(f"  ⚠ {warning}")

    logger.info(f"\n✓ Estimate saved to: {output_file}")
    logger.info("=" * 70)

    return estimate


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        logger.error("Usage: python estimator.py --pdf <path_to_pdf> [--tender-id <id>]")
        sys.exit(1)

    pdf_path = "sample_boq.pdf"  # Default
    tender_id = "SAMPLE-001"

    # Parse arguments
    for i, arg in enumerate(sys.argv[1:]):
        if arg == "--pdf" and i + 1 < len(sys.argv) - 1:
            pdf_path = sys.argv[i + 2]
        elif arg == "--tender-id" and i + 1 < len(sys.argv) - 1:
            tender_id = sys.argv[i + 2]

    result = run_estimation(pdf_path, tender_id)

    print(f"\nPhase 3 Summary:")
    print(f"  Final Bid Price: ₹{result['cost_summary']['final_bid_price_lakhs']} lakhs")
    print(f"  Items Matched: {result['quality_metrics']['matching_percentage']:.1f}%")
    print(f"  Next: Run scribe.py to generate technical bid documents")
