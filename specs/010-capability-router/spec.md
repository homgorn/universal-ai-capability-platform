# Feature Specification: Capability Router (P1 #11)

**Branch**: `010-capability-router` | **Date**: 2026-12-10 | **Status**: Draft

## User Scenarios
### US1 - Two stages never merged (P1)
Stage A selects implementations satisfying semantic goal + contract. Stage B selects the
concrete provider endpoint at runtime. They are separate functions with separate records.

### US2 - Hard gates before scoring (P1)
Seven gates (policy/legal, input/output compatibility, security/trust, auth, channel, availability,
budget) reject candidates before any ranking.

### US3 - Recorded decision (P2)
Every decision records candidate set, rejection reasons, selected candidate, ranking profile,
policy version and timestamp.

## Requirements
- FR-001: two distinct router stages.
- FR-002: 7 hard gates before scoring.
- FR-003: ranking profiles from evaluation module.
- FR-004: decision record with all fields.
- FR-005: invalid candidates excluded before scoring.
- FR-006: deterministic for identical inputs.

## Success Criteria
- SC-001: 0 invalid candidates scored.
- SC-002: 100% decisions have complete records.
- SC-003: deterministic ordering.

## RU
Двухэтапный роутер: Capability Router и Provider Router не сливаются; 7 hard gates до скоринга;
полная запись решения (кандидаты, причины отклонения, профиль, версия политики, время).