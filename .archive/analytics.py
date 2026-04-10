"""
ANALYTICS & MONITORING SYSTEM

Tracks all phases of the tender bidding pipeline and provides insights
for optimization, performance monitoring, and decision-making.

Generates:
- Daily analytics reports
- Phase-specific metrics
- Performance dashboards
- Optimization recommendations
"""

import json
import csv
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PipelineAnalytics:
    """Main analytics class for tracking pipeline performance"""

    def __init__(self, analytics_dir: str = "analytics"):
        self.analytics_dir = analytics_dir
        self.create_analytics_dir()

    def create_analytics_dir(self):
        """Create analytics directory if it doesn't exist"""
        Path(self.analytics_dir).mkdir(exist_ok=True)
        logger.info(f"✓ Analytics directory ready: {self.analytics_dir}")

    # ============================================================================
    # PHASE 1: DISCOVERY ANALYTICS
    # ============================================================================

    def analyze_discovery(self, tenders_file: str = "tenders.json") -> Dict:
        """Analyze Phase 1 (discovery) performance"""

        if not Path(tenders_file).exists():
            logger.warning(f"Tenders file not found: {tenders_file}")
            return {}

        with open(tenders_file, "r") as f:
            data = json.load(f)

        tenders = data.get("tenders", [])

        # Calculate metrics
        metrics = {
            "phase": "discovery",
            "timestamp": datetime.now().isoformat(),
            "total_tenders_discovered": len(tenders),
            "high_relevance": sum(1 for t in tenders if t.get("relevance_score", 0) >= 0.8),
            "medium_relevance": sum(1 for t in tenders if 0.5 <= t.get("relevance_score", 0) < 0.8),
            "low_relevance": sum(1 for t in tenders if t.get("relevance_score", 0) < 0.5),
            "by_portal": {},
            "keyword_frequency": {},
            "value_distribution": {
                "under_100_lakhs": sum(1 for t in tenders if t.get("tender_value_lakhs", 0) < 100),
                "100_to_500_lakhs": sum(1 for t in tenders if 100 <= t.get("tender_value_lakhs", 0) <= 500),
                "over_500_lakhs": sum(1 for t in tenders if t.get("tender_value_lakhs", 0) > 500),
            },
            "average_tender_value_lakhs": sum(t.get("tender_value_lakhs", 0) for t in tenders) / len(tenders) if tenders else 0,
        }

        # Portal breakdown
        for tender in tenders:
            portal = tender.get("portal", "Unknown")
            metrics["by_portal"][portal] = metrics["by_portal"].get(portal, 0) + 1

        # Keyword frequency
        for tender in tenders:
            for keyword in tender.get("keywords_matched", []):
                metrics["keyword_frequency"][keyword] = metrics["keyword_frequency"].get(keyword, 0) + 1

        # Save
        output_file = f"{self.analytics_dir}/phase1_discovery_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w") as f:
            json.dump(metrics, f, indent=2)

        logger.info(f"✓ Discovery analytics saved: {output_file}")
        return metrics

    # ============================================================================
    # PHASE 2: ELIGIBILITY ANALYTICS
    # ============================================================================

    def analyze_eligibility(self, eligibility_file: str = "eligible_tenders.json") -> Dict:
        """Analyze Phase 2 (eligibility) performance"""

        if not Path(eligibility_file).exists():
            logger.warning(f"Eligibility file not found: {eligibility_file}")
            return {}

        with open(eligibility_file, "r") as f:
            data = json.load(f)

        summary = data.get("assessment_summary", {})
        assessments = data.get("assessments", [])

        # Calculate metrics
        total = summary.get("total_assessed", 0)
        go = summary.get("go", 0)
        no_go = summary.get("no_go", 0)

        metrics = {
            "phase": "eligibility",
            "timestamp": datetime.now().isoformat(),
            "total_assessed": total,
            "go_count": go,
            "no_go_count": no_go,
            "conditional_count": summary.get("conditional", 0),
            "go_percentage": (go / total * 100) if total > 0 else 0,
            "failure_reasons": {
                "turnover_failed": 0,
                "license_failed": 0,
                "experience_failed": 0,
            },
            "eligible_tender_values_lakhs": [],
        }

        # Analyze failures
        for assessment in assessments:
            if assessment.get("go_no_go") != "GO":
                criteria = assessment.get("criteria_results", {})
                if not criteria.get("turnover", {}).get("pass"):
                    metrics["failure_reasons"]["turnover_failed"] += 1
                if not criteria.get("license", {}).get("pass"):
                    metrics["failure_reasons"]["license_failed"] += 1
                if not criteria.get("experience", {}).get("pass"):
                    metrics["failure_reasons"]["experience_failed"] += 1

        # Track eligible tender values (for pattern recognition)
        for assessment in assessments:
            if assessment.get("go_no_go") == "GO":
                # Get original tender value from tenders.json if available
                tender_value = assessment.get("tender_value", 0)
                if tender_value:
                    metrics["eligible_tender_values_lakhs"].append(tender_value)

        # Save
        output_file = f"{self.analytics_dir}/phase2_eligibility_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w") as f:
            json.dump(metrics, f, indent=2)

        logger.info(f"✓ Eligibility analytics saved: {output_file}")
        return metrics

    # ============================================================================
    # PHASE 3: ESTIMATION ANALYTICS
    # ============================================================================

    def analyze_estimations(self, cost_estimate_pattern: str = "cost_estimate_*.json") -> Dict:
        """Analyze Phase 3 (estimation) performance across all tenders"""

        # Find all cost estimate files
        estimate_files = list(Path(".").glob(cost_estimate_pattern))

        if not estimate_files:
            logger.warning("No cost estimate files found")
            return {}

        metrics = {
            "phase": "estimation",
            "timestamp": datetime.now().isoformat(),
            "total_estimates": len(estimate_files),
            "average_matching_percentage": 0,
            "average_bid_value_lakhs": 0,
            "unmatched_items_analysis": {},
            "profit_margin_statistics": {
                "standard_15_percent": 0,
                "custom_margins": 0,
            },
            "item_categories_distribution": {},
            "quality_scores": {
                "excellent_90_plus": 0,
                "good_80_to_90": 0,
                "fair_70_to_80": 0,
                "poor_below_70": 0,
            },
        }

        matching_percentages = []
        bid_values = []

        for estimate_file in estimate_files:
            try:
                with open(estimate_file, "r") as f:
                    data = json.load(f)

                # Track quality metrics
                quality = data.get("quality_metrics", {})
                matching_pct = quality.get("matching_percentage", 0)
                matching_percentages.append(matching_pct)

                # Quality scoring
                if matching_pct >= 90:
                    metrics["quality_scores"]["excellent_90_plus"] += 1
                elif matching_pct >= 80:
                    metrics["quality_scores"]["good_80_to_90"] += 1
                elif matching_pct >= 70:
                    metrics["quality_scores"]["fair_70_to_80"] += 1
                else:
                    metrics["quality_scores"]["poor_below_70"] += 1

                # Bid values
                cost_summary = data.get("cost_summary", {})
                bid_value = cost_summary.get("final_bid_price_lakhs", 0)
                bid_values.append(bid_value)

                # Track unmatched items
                for item in data.get("boq_items", []):
                    if item.get("pricing_status") == "UNMATCHED":
                        description = item.get("description", "Unknown")
                        metrics["unmatched_items_analysis"][description] = \
                            metrics["unmatched_items_analysis"].get(description, 0) + 1

            except Exception as e:
                logger.error(f"Error analyzing {estimate_file}: {e}")

        # Calculate averages
        if matching_percentages:
            metrics["average_matching_percentage"] = sum(matching_percentages) / len(matching_percentages)

        if bid_values:
            metrics["average_bid_value_lakhs"] = sum(bid_values) / len(bid_values)

        # Save
        output_file = f"{self.analytics_dir}/phase3_estimation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w") as f:
            json.dump(metrics, f, indent=2)

        logger.info(f"✓ Estimation analytics saved: {output_file}")
        return metrics

    # ============================================================================
    # PHASE 4: BID WRITING ANALYTICS
    # ============================================================================

    def analyze_bid_writing(self, bid_pattern: str = "technical_bid_*.txt") -> Dict:
        """Analyze Phase 4 (bid writing) performance"""

        bid_files = list(Path(".").glob(bid_pattern))

        if not bid_files:
            logger.warning("No bid files found")
            return {}

        metrics = {
            "phase": "bid_writing",
            "timestamp": datetime.now().isoformat(),
            "total_bids_generated": len(bid_files),
            "average_document_length_pages": 0,
            "section_completeness": {
                "method_statement": sum(1 for f in bid_files if self._has_section(f, "METHOD STATEMENT")),
                "mobilization_plan": sum(1 for f in bid_files if self._has_section(f, "MOBILIZATION")),
                "quality_plan": sum(1 for f in bid_files if self._has_section(f, "QUALITY")),
            },
            "generated_today": 0,
            "generation_time_estimate_minutes": 5,
        }

        # Count bids generated today
        today = datetime.now().date()
        for bid_file in bid_files:
            if datetime.fromtimestamp(bid_file.stat().st_mtime).date() == today:
                metrics["generated_today"] += 1

        # Save
        output_file = f"{self.analytics_dir}/phase4_bidwriting_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w") as f:
            json.dump(metrics, f, indent=2)

        logger.info(f"✓ Bid writing analytics saved: {output_file}")
        return metrics

    @staticmethod
    def _has_section(file_path: Path, section_name: str) -> bool:
        """Check if bid document contains a section"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                return section_name.upper() in content.upper()
        except Exception:
            return False

    # ============================================================================
    # OVERALL PIPELINE ANALYTICS
    # ============================================================================

    def generate_pipeline_summary(self) -> Dict:
        """Generate overall pipeline performance summary"""

        summary = {
            "timestamp": datetime.now().isoformat(),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "pipeline_status": "active",
            "phases": {},
            "daily_stats": {},
            "weekly_trends": {},
            "optimization_recommendations": [],
        }

        # Analyze each phase
        logger.info("\n" + "=" * 70)
        logger.info("PIPELINE ANALYTICS SUMMARY")
        logger.info("=" * 70)

        # Phase 1
        discovery = self.analyze_discovery()
        if discovery:
            summary["phases"]["discovery"] = discovery
            logger.info(f"\n[Phase 1] Discovery:")
            logger.info(f"  Tenders discovered: {discovery.get('total_tenders_discovered', 0)}")
            logger.info(f"  High relevance: {discovery.get('high_relevance', 0)}")
            logger.info(f"  Avg value: ₹{discovery.get('average_tender_value_lakhs', 0):.0f} lakhs")

        # Phase 2
        eligibility = self.analyze_eligibility()
        if eligibility:
            summary["phases"]["eligibility"] = eligibility
            logger.info(f"\n[Phase 2] Eligibility:")
            logger.info(f"  Total assessed: {eligibility.get('total_assessed', 0)}")
            logger.info(f"  GO (eligible): {eligibility.get('go_count', 0)} ({eligibility.get('go_percentage', 0):.1f}%)")

        # Phase 3
        estimation = self.analyze_estimations()
        if estimation:
            summary["phases"]["estimation"] = estimation
            logger.info(f"\n[Phase 3] Estimation:")
            logger.info(f"  Estimates generated: {estimation.get('total_estimates', 0)}")
            logger.info(f"  Avg matching: {estimation.get('average_matching_percentage', 0):.1f}%")
            logger.info(f"  Avg bid value: ₹{estimation.get('average_bid_value_lakhs', 0):.0f} lakhs")

        # Phase 4
        bidwriting = self.analyze_bid_writing()
        if bidwriting:
            summary["phases"]["bid_writing"] = bidwriting
            logger.info(f"\n[Phase 4] Bid Writing:")
            logger.info(f"  Bids generated: {bidwriting.get('total_bids_generated', 0)}")
            logger.info(f"  Generated today: {bidwriting.get('generated_today', 0)}")

        # Generate recommendations
        summary["optimization_recommendations"] = self._generate_recommendations(summary)

        logger.info("\n" + "=" * 70)
        logger.info("OPTIMIZATION RECOMMENDATIONS:")
        logger.info("=" * 70)
        for i, rec in enumerate(summary["optimization_recommendations"], 1):
            logger.info(f"\n{i}. {rec['title']}")
            logger.info(f"   Impact: {rec['impact']}")
            logger.info(f"   Action: {rec['action']}")

        # Save summary
        output_file = f"{self.analytics_dir}/pipeline_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, "w") as f:
            json.dump(summary, f, indent=2)

        logger.info(f"\n✓ Pipeline summary saved: {output_file}")
        logger.info("=" * 70 + "\n")

        return summary

    @staticmethod
    def _generate_recommendations(summary: Dict) -> List[Dict]:
        """Generate optimization recommendations based on analytics"""

        recommendations = []

        # Check matching percentage
        estimation = summary.get("phases", {}).get("estimation", {})
        matching_pct = estimation.get("average_matching_percentage", 0)

        if matching_pct < 85:
            recommendations.append({
                "title": "Improve BOQ Matching Quality",
                "current": f"{matching_pct:.1f}%",
                "target": "90%+",
                "impact": "Better cost estimates → Higher bid success",
                "action": f"Add {int(100 - matching_pct)} more items to master_prices.csv (focus on: {list(estimation.get('unmatched_items_analysis', {}).keys())[:3]})"
            })

        # Check eligibility rate
        eligibility = summary.get("phases", {}).get("eligibility", {})
        go_pct = eligibility.get("go_percentage", 0)

        if go_pct < 30:
            recommendations.append({
                "title": "Expand Tender Scope",
                "current": f"{go_pct:.1f}% eligible",
                "target": "40%+",
                "impact": "More bidding opportunities",
                "action": "Review failure reasons and consider expanding experience claims or turnover targets"
            })

        # Check discovery volume
        discovery = summary.get("phases", {}).get("discovery", {})
        discovered = discovery.get("total_tenders_discovered", 0)

        if discovered < 10:
            recommendations.append({
                "title": "Increase Portal Scanning",
                "current": f"{discovered} tenders/scan",
                "target": "100+ tenders/day",
                "impact": "More opportunities to bid on",
                "action": "Enable Firecrawl API for real portal scraping (currently using sample data)"
            })

        # Check keyword performance
        keywords = discovery.get("keyword_frequency", {})
        if keywords:
            best_keyword = max(keywords, key=keywords.get)
            recommendations.append({
                "title": "Focus on High-Performing Keywords",
                "current": f"Top keyword: '{best_keyword}' ({keywords[best_keyword]} matches)",
                "target": "Prioritize relevant keywords",
                "impact": "Better tender filtering",
                "action": f"Update radar.py to prioritize keywords like: 110kV, {best_keyword}, Transformer"
            })

        return recommendations


def run_daily_analytics():
    """Run full analytics suite (typically called daily)"""

    logger.info("\n" + "=" * 80)
    logger.info("RUNNING DAILY ANALYTICS")
    logger.info("=" * 80)

    analytics = PipelineAnalytics()
    summary = analytics.generate_pipeline_summary()

    return summary


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--full":
        # Run complete analytics
        run_daily_analytics()
    else:
        # Run individual phase analytics
        analytics = PipelineAnalytics()

        print("\nAvailable analytics modules:")
        print("  python analytics.py --discovery    (Phase 1)")
        print("  python analytics.py --eligibility  (Phase 2)")
        print("  python analytics.py --estimation   (Phase 3)")
        print("  python analytics.py --bidwriting   (Phase 4)")
        print("  python analytics.py --full         (All phases + recommendations)")
        print("  python analytics.py --summary      (Overall summary)\n")

        # Display sample output
        print("Analytics system ready. Use --full flag for complete analysis.")
