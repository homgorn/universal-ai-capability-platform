"""Decision record tests (US3, SC-002, SC-003)."""

from __future__ import annotations

from uaicp.evaluation.evaluator import evaluate
from uaicp.routing.router import route_capability

CANDIDATE = {
    "tool_id": "a", "license": "mit", "compatible": True, "trust_tier": "T3",
    "auth_ready": True, "channel_ok": True, "available": True,
}


def test_decision_record_complete_and_deterministic():
    evals = [evaluate("a", evidence={"quality": {"value": 0.9, "mark": "MEASURED"}})]
    d1 = route_capability([CANDIDATE], evals, profile="QUALITY_FIRST")
    d2 = route_capability([CANDIDATE], evals, profile="QUALITY_FIRST")
    record = d1.as_dict()
    for key in ("stage", "profile", "policy_version", "candidates", "rejected", "selected", "timestamp"):
        assert key in record
    assert d1.selected == d2.selected
    assert d1.candidates == d2.candidates