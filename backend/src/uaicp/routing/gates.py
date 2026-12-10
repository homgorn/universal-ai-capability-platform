"""Hard gates applied before any ranking (SPECS.md §8)."""

from __future__ import annotations

from dataclasses import dataclass

GATES = (
    "policy_legal",
    "io_compatibility",
    "security_trust",
    "auth",
    "channel",
    "availability",
    "budget",
)


@dataclass
class GateResult:
    passed: bool
    reason: str = ""


def check_gates(candidate: dict) -> list[tuple[str, GateResult]]:
    """Return every gate verdict; a failed gate rejects before scoring."""
    results: list[tuple[str, GateResult]] = []
    results.append((
        "policy_legal",
        GateResult(candidate.get("license") not in (None, "unknown", "restricted"),
                   "license unknown or restricted"),
    ))
    results.append((
        "io_compatibility",
        GateResult(bool(candidate.get("compatible", False)), "input/output contract mismatch"),
    ))
    trust = candidate.get("trust_tier", "T0")
    results.append((
        "security_trust",
        GateResult(str(trust) in ("T2", "T3", "T4"), "trust tier below T2"),
    ))
    results.append((
        "auth",
        GateResult(bool(candidate.get("auth_ready", False)), "auth not configured"),
    ))
    results.append((
        "channel",
        GateResult(bool(candidate.get("channel_ok", False)), "channel constraint failure"),
    ))
    results.append((
        "availability",
        GateResult(bool(candidate.get("available", False)), "candidate unavailable"),
    ))
    budget = candidate.get("estimated_cost")
    max_budget = candidate.get("max_cost", float("inf"))
    results.append((
        "budget",
        GateResult(budget is None or budget <= max_budget, "estimated cost exceeds budget"),
    ))
    return results


def passed(candidate: dict) -> tuple[bool, list[str]]:
    failures = [name for name, result in check_gates(candidate) if not result.passed]
    return (not failures), failures