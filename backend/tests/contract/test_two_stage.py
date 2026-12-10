"""Two-stage routing tests (US1)."""

from __future__ import annotations

from uaicp.evaluation.evaluator import evaluate
from uaicp.routing.router import route_capability, route_provider

CANDIDATES = [
    {"tool_id": "a", "license": "mit", "compatible": True, "trust_tier": "T3",
     "auth_ready": True, "channel_ok": True, "available": True},
    {"tool_id": "b", "license": "unknown", "compatible": True, "trust_tier": "T3",
     "auth_ready": True, "channel_ok": True, "available": True},
]
EVALUATIONS = [
    evaluate("a", evidence={"quality": {"value": 0.9, "mark": "MEASURED"}}),
    evaluate("b", evidence={"quality": {"value": 0.8, "mark": "MEASURED"}}),
]


def test_capability_stage_excludes_gate_failures():
    decision = route_capability(CANDIDATES, EVALUATIONS, profile="QUALITY_FIRST")
    assert decision.stage == "capability"
    assert decision.selected == "a"
    assert "b" in decision.rejected


def test_provider_stage_is_separate():
    providers = [
        {"provider_id": "hf", "license": "mit", "compatible": True, "trust_tier": "T3",
         "auth_ready": True, "channel_ok": True, "available": True, "estimated_cost": 0.2},
        {"provider_id": "replicate", "license": "mit", "compatible": True, "trust_tier": "T3",
         "auth_ready": True, "channel_ok": True, "available": True, "estimated_cost": 0.1},
    ]
    decision = route_provider(providers, profile="CHEAPEST_VALID")
    assert decision.stage == "provider"
    assert decision.selected == "replicate"