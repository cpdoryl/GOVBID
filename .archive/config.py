"""
Model Routing Configuration for Vijaya EPC Optimizer

This module defines which AI model is used for each phase.
Adjust these values to optimize cost vs. quality trade-offs.
"""

from dataclasses import dataclass
from typing import Literal

@dataclass
class ModelConfig:
    """Model routing for each phase of the EPC bidding pipeline"""

    # Phase 1: Tender Discovery (high-volume, low-logic task)
    # Gemini 1.5 Flash is 98% cheaper than Claude Sonnet
    discovery_model: str = "gemini-1.5-flash"

    # Phase 2: Eligibility Assessment (simple Yes/No logic)
    # GPT-4o-mini is ultra-cheap for binary decisions
    eligibility_model: str = "gpt-4o-mini"

    # Phase 3: BOQ Extraction & Costing (critical for accuracy)
    # Claude 3.5 Sonnet excels at table parsing and spatial logic
    # A single mistake can cost lakhs — worth the extra cost
    boq_model: str = "claude-3-5-sonnet-20241022"

    # Phase 4: Technical Bid Writing (critical for winning)
    # Sonnet writes better engineering narratives than GPT
    # Government engineers look for professional documentation
    writing_model: str = "claude-3-5-sonnet-20241022"


# Global config instance
config = ModelConfig()


# Cost estimates (approximate, per 1M tokens, in USD)
COST_REFERENCE = {
    "gemini-1.5-flash": {
        "input": 0.075,
        "output": 0.3,
        "reason": "Ultra-low cost, high-volume scanning"
    },
    "gpt-4o-mini": {
        "input": 0.15,
        "output": 0.6,
        "reason": "Low cost, excellent for structured logic"
    },
    "claude-3-5-sonnet-20241022": {
        "input": 3.0,
        "output": 15.0,
        "reason": "Higher cost, critical for accuracy & quality"
    },
}


def get_model_for_phase(phase: Literal["discovery", "eligibility", "boq", "writing"]) -> str:
    """Get the configured model for a given phase"""
    if phase == "discovery":
        return config.discovery_model
    elif phase == "eligibility":
        return config.eligibility_model
    elif phase == "boq":
        return config.boq_model
    elif phase == "writing":
        return config.writing_model
    else:
        raise ValueError(f"Unknown phase: {phase}")


def estimate_cost(phase: str, input_tokens: int, output_tokens: int) -> dict:
    """Estimate API cost for a given phase"""
    model = get_model_for_phase(phase)
    cost_data = COST_REFERENCE.get(model, {})

    input_cost = (input_tokens / 1_000_000) * cost_data.get("input", 0)
    output_cost = (output_tokens / 1_000_000) * cost_data.get("output", 0)

    return {
        "phase": phase,
        "model": model,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "input_cost_usd": round(input_cost, 4),
        "output_cost_usd": round(output_cost, 4),
        "total_cost_usd": round(input_cost + output_cost, 4),
    }


if __name__ == "__main__":
    # Display current configuration
    print("=" * 60)
    print("VIJAYA EPC OPTIMIZER — MODEL ROUTING CONFIG")
    print("=" * 60)
    print(f"Phase 1 (Discovery):    {config.discovery_model}")
    print(f"Phase 2 (Eligibility):  {config.eligibility_model}")
    print(f"Phase 3 (BOQ Analysis): {config.boq_model}")
    print(f"Phase 4 (Bid Writing):  {config.writing_model}")
    print("=" * 60)
