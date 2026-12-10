"""Hard gate tests (US2, SC-001)."""

from __future__ import annotations

from uaicp.routing.gates import check_gates, passed

VALID = {
    "tool_id": "t1",
    "license": "mit",
    "compatible": True,
    "trust_tier": "T2",
    "auth_ready": True,
    "channel_ok": True,
    "available": True,
    "estimated_cost": 0.1,
    "max_cost": 1.0,
}


def test_valid_candidate_passes_all_gates():
    ok, failures = passed(dict(VALID))
    assert ok and failures == []
    assert len(check_gates(VALID)) == 7


def test_invalid_candidates_rejected_before_scoring():
    candidate = dict(VALID, license="unknown", compatible=False, trust_tier="T0")
    ok, failures = passed(candidate)
    assert not ok
    assert "policy_legal" in failures
    assert "io_compatibility" in failures
    assert "security_trust" in failures


def test_budget_gate():
    ok, failures = passed(dict(VALID, estimated_cost=5.0))
    assert not ok and "budget" in failures