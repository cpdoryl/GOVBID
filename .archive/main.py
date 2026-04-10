"""
VIJAYA EPC OPTIMIZER — Master Orchestrator

Master script that runs the complete 4-phase tender bidding pipeline:
  1. Phase 1: RADAR (Tender Discovery) — Gemini 1.5 Flash
  2. Phase 2: GATEKEEPER (Eligibility) — GPT-4o-mini
  3. Phase 3: ESTIMATOR (BOQ Costing) — Claude 3.5 Sonnet
  4. Phase 4: SCRIBE (Bid Writing) — Claude 3.5 Sonnet

USAGE:
  # Run complete pipeline
  python main.py

  # Run specific phase
  python main.py --phase discovery
  python main.py --phase eligibility
  python main.py --phase estimate --pdf /path/to/tender.pdf --tender-id KPTCL-001
  python main.py --phase bid --tender-id KPTCL-001 --tender-name "Project Name"

  # Run with custom config
  python main.py --config custom_config.py
"""

import sys
import logging
import argparse
from datetime import datetime
import json

# Import phase modules
import radar
import gatekeeper
import estimator
import scribe
import config as config_module

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)-8s | %(message)s"
)
logger = logging.getLogger(__name__)


def print_banner():
    """Print startup banner"""
    banner = """
================================================================================
                  VIJAYA EPC OPTIMIZER — TENDER BIDDING AGENT
================================================================================

  Phase 1: RADAR (Discovery)        -> Gemini 1.5 Flash (Ultra-low cost)
  Phase 2: GATEKEEPER (Eligibility) -> GPT-4o-mini (Ultra-low cost)
  Phase 3: ESTIMATOR (BOQ Costing)  -> Claude 3.5 Sonnet (Critical accuracy)
  Phase 4: SCRIBE (Bid Writing)     -> Claude 3.5 Sonnet (Critical quality)

  Model-Routed for Cost Optimization & Quality

================================================================================
    """
    print(banner)


def run_full_pipeline():
    """
    Run complete 4-phase pipeline sequentially.

    Assumes:
      1. Tenders discovered (Phase 1)
      2. Eligibility assessed (Phase 2)
      3. For each eligible tender, run estimation
      4. Generate bid documents
    """
    logger.info("\n" + "=" * 80)
    logger.info("RUNNING FULL PIPELINE (All 4 Phases)")
    logger.info("=" * 80)

    start_time = datetime.now()
    results = {}

    # Phase 1: Discovery
    logger.info("\n[PHASE 1/4] RADAR — Tender Discovery")
    logger.info("-" * 80)
    discovery_result = radar.run_discovery(mode="manual")
    results["phase_1_discovery"] = discovery_result
    tenders_found = discovery_result.get("tenders_discovered", 0)

    if tenders_found == 0:
        logger.warning("No tenders discovered. Exiting pipeline.")
        return results

    # Phase 2: Eligibility Assessment
    logger.info("\n[PHASE 2/4] GATEKEEPER — Eligibility Assessment")
    logger.info("-" * 80)
    eligibility_result = gatekeeper.run_eligibility_assessment("tenders.json")
    results["phase_2_eligibility"] = eligibility_result
    eligible_count = len(eligibility_result.get("eligible_for_bidding", []))

    if eligible_count == 0:
        logger.warning("No eligible tenders. Stopping pipeline.")
        return results

    # Phase 3 & 4: For each eligible tender, estimate and write bid
    msg = f"\n[PHASE 3&4] Processing {eligible_count} eligible tender(s)..."
    logger.info(msg)
    logger.info("-" * 80)

    for i, tender_assessment in enumerate(
        eligibility_result.get("eligible_for_bidding", []), 1
    ):
        tender_id = tender_assessment["tender_id"]
        title = tender_assessment["title"]

        logger.info(f"\n  Tender {i}/{eligible_count}: {tender_id}")

        # Phase 3: Estimation
        logger.info("    -> Phase 3: Estimating BOQ & Costing...")
        estimate_result = estimator.run_estimation(
            pdf_path="sample_boq.pdf",
            tender_id=tender_id
        )
        results[f"phase_3_estimate_{tender_id}"] = estimate_result

        # Phase 4: Bid Writing
        logger.info("    -> Phase 4: Generating technical bid...")
        bid_result = scribe.run_bid_writing(
            tender_id=tender_id,
            tender_name=title
        )
        results[f"phase_4_bid_{tender_id}"] = bid_result

        final_price = estimate_result["cost_summary"][
            "final_bid_price_lakhs"
        ]
        logger.info(f"    * Bid price: Rs {final_price} lakhs")

    # Summary
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds() / 60

    logger.info("\n" + "=" * 80)
    logger.info("PIPELINE COMPLETE")
    logger.info("=" * 80)
    logger.info(f"Time elapsed: {duration:.1f} minutes")
    logger.info(f"Tenders discovered: {tenders_found}")
    logger.info(f"Eligible for bidding: {eligible_count}")
    logger.info(f"Bids generated: {eligible_count}")
    logger.info("=" * 80)

    # Save pipeline summary
    summary = {
        "pipeline": "full_4_phases",
        "timestamp": datetime.now().isoformat(),
        "duration_minutes": round(duration, 2),
        "statistics": {
            "tenders_discovered": tenders_found,
            "eligible_tenders": eligible_count,
            "bids_generated": eligible_count
        },
        "phases_completed": ["discovery", "eligibility", "estimation", "bid_writing"],
        "output_files": [
            "tenders.json",
            "eligible_tenders.json",
            f"cost_estimate_*.json (for {eligible_count} tenders)",
            f"technical_bid_*.txt (for {eligible_count} tenders)"
        ]
    }

    with open("pipeline_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    logger.info("✓ Pipeline summary saved to pipeline_summary.json")

    return results


def main():
    """Main entry point with argument parsing"""
    print_banner()

    parser = argparse.ArgumentParser(
        description="Vijaya EPC Optimizer — AI Agent for Tender Bidding",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                                    # Run full pipeline
  python main.py --phase discovery                  # Run Phase 1 only
  python main.py --phase eligibility                # Run Phase 2 only
  python main.py --phase estimate --pdf tender.pdf  # Run Phase 3
  python main.py --phase bid --tender-id KPTCL-001  # Run Phase 4
        """
    )

    parser.add_argument(
        "--phase",
        choices=["discovery", "eligibility", "estimate", "bid"],
        help="Run specific phase (default: all 4 phases)"
    )

    parser.add_argument(
        "--pdf",
        default="sample_boq.pdf",
        help="Path to tender BOQ PDF (for Phase 3)"
    )

    parser.add_argument(
        "--tender-id",
        default="SAMPLE-001",
        help="Tender ID (for Phase 3 & 4)"
    )

    parser.add_argument(
        "--tender-name",
        default="Sample EPC Project",
        help="Tender name (for Phase 4)"
    )

    parser.add_argument(
        "--tender-file",
        default="tenders.json",
        help="Input tender file (for Phase 2)"
    )

    parser.add_argument(
        "--config",
        help="Custom config file (optional)"
    )

    args = parser.parse_args()

    # Load custom config if provided
    if args.config:
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("custom_config", args.config)
            custom_config = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(custom_config)
            config_module.config = custom_config.config
            logger.info(f"✓ Loaded custom config from {args.config}")
        except Exception as e:
            logger.error(f"Failed to load custom config: {e}")
            sys.exit(1)

    try:
        # Route to appropriate phase or run full pipeline
        if args.phase == "discovery":
            logger.info("\n[PHASE 1] RADAR — Tender Discovery\n")
            radar.run_discovery(mode="manual")

        elif args.phase == "eligibility":
            logger.info("\n[PHASE 2] GATEKEEPER — Eligibility Assessment\n")
            gatekeeper.run_eligibility_assessment(args.tender_file)

        elif args.phase == "estimate":
            logger.info("\n[PHASE 3] ESTIMATOR — BOQ Extraction & Costing\n")
            estimator.run_estimation(args.pdf, args.tender_id)

        elif args.phase == "bid":
            logger.info("\n[PHASE 4] SCRIBE — Technical Bid Writing\n")
            scribe.run_bid_writing(args.tender_id, args.tender_name)

        else:
            # Run full pipeline
            run_full_pipeline()

        logger.info("\n✓ Execution completed successfully\n")

    except KeyboardInterrupt:
        logger.warning("\n⚠ Pipeline interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"\n✗ Pipeline failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
