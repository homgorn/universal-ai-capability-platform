# Implementation Plan: Capability Router

**Branch**: `010-capability-router` | **Date**: 2026-12-10

## Summary
Two-stage router with hard gates and recorded decisions; ranking delegated to the evaluator
profiles. Pure deterministic logic, no network.

## Technical Context
Python 3.13, existing `uaicp.evaluation` and `uaicp.validation`, pytest. No new datastore.

## Constitution Check
Two-stage routing (PASS), evidence (PASS), tests (PASS), simplicity (PASS).

## Structure
`backend/src/uaicp/routing/{gates.py,router.py}` + tests.

## RU
Роутинг: gates.py + router.py; без сети; детерминированно.