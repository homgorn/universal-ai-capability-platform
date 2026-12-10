"""Two-stage routing with recorded decisions (SPECS.md §8, ADR-003)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

from uaicp.evaluation.evaluator import Evaluation
from uaicp.evaluation.ranking import rank
from uaicp.routing.gates import passed


@dataclass
class Decision:
    stage: str
    profile: str
    policy_version: str
    candidates: list[str] = field(default_factory=list)
    rejected: dict[str, str] = field(default_factory=dict)
    selected: str | None = None
    timestamp: str = ""

    def as_dict(self) -> dict:
        return {
            "stage": self.stage,
            "profile": self.profile,
            "policy_version": self.policy_version,
            "candidates": self.candidates,
            "rejected": self.rejected,
            "selected": self.selected,
            "timestamp": self.timestamp,
        }


def _now() -> str:
    return datetime.now(UTC).isoformat()


def route_capability(
    candidates: list[dict],
    evaluations: list[Evaluation],
    *,
    profile: str,
    policy_version: str = "v1",
) -> Decision:
    """Stage A: choose an implementation satisfying the semantic goal + contract."""
    decision = Decision("capability", profile, policy_version, timestamp=_now())
    evaluations_by_id = {e.tool_id: e for e in evaluations}

    eligible: list[Evaluation] = []
    for candidate in candidates:
        tool_id = candidate["tool_id"]
        decision.candidates.append(tool_id)
        ok, failures = passed(candidate)
        if not ok:
            decision.rejected[tool_id] = ", ".join(failures)
            continue
        evaluation = evaluations_by_id.get(tool_id)
        if evaluation is None:
            decision.rejected[tool_id] = "no evaluation"
            continue
        eligible.append(evaluation)

    ranked = rank(eligible, profile)
    best = next((r for r in ranked if not r.verify and r.score is not None), None)
    if best:
        decision.selected = best.tool_id
        for r in ranked:
            if r.tool_id != best.tool_id and r.tool_id not in decision.rejected:
                decision.rejected[r.tool_id] = r.reason or "lower rank"
    return decision


def route_provider(
    providers: list[dict],
    *,
    profile: str,
    policy_version: str = "v1",
) -> Decision:
    """Stage B: choose the concrete runtime endpoint, separate from Stage A."""
    decision = Decision("provider", profile, policy_version, timestamp=_now())
    eligible = []
    for provider in providers:
        provider_id = provider["provider_id"]
        decision.candidates.append(provider_id)
        ok, failures = passed(provider)
        if not ok:
            decision.rejected[provider_id] = ", ".join(failures)
            continue
        eligible.append(provider)

    # Deterministic provider choice: lowest estimated cost among eligible, then name.
    if eligible:
        best = sorted(eligible, key=lambda p: (p.get("estimated_cost") or 0, p["provider_id"]))[0]
        decision.selected = best["provider_id"]
        for p in eligible:
            if p["provider_id"] != best["provider_id"]:
                decision.rejected[p["provider_id"]] = "higher cost or later id"
    return decision