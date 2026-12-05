# SupportLens AI

Evidence-driven software issue triage with uncertainty-aware classification.

## Status
Milestone M0: initial runnable rule-based baseline. No trained ML model or measured accuracy yet.

## Problem
Public software issue reports contain mixed concerns. Manual triage is costly, and a classifier that guesses confidently can misroute issues. We investigate whether text classification with an explicit human-review option improves triage reliability. Unlike a usability-only classifier, this project targets multiple issue categories and measures the trade-off between coverage and error. It does not claim to establish root causes or detect vulnerabilities from text alone.

## Scope
Input: issue title and body. Output: suggested category, matched evidence, and review status. Categories: bug, performance, security, usability, other. Security labels are triage hints, not confirmed vulnerabilities. Ambiguous reports must go to human review. Initial rules are deterministic; later models must beat this baseline on independently reviewed data.

## Quick start (Windows PowerShell, Python 3.11+)
```powershell
python -m unittest discover -s tests -v
python -m supportlens "Page loads slowly" "Latency increased after update"
```
No third-party packages are needed for M0.

## Roadmap and gates
| Milestone | Deliverable | Acceptance gate |
|---|---|---|
| M0 | Rule baseline and tests | Offline tests pass, ambiguous reports abstain |
| M1 | Public issue dataset and provenance | License/terms review, redaction, deduplication, documented label rubric |
| M2 | TF-IDF + logistic regression | Repository/time-separated evaluation; macro F1, per-class recall, coverage and error reported |
| M3 | Calibrated abstention | Threshold chosen on validation only; test set untouched |
| M4 | FastAPI and dashboard | Input bounds, no secrets, integration tests, accessible UI |
| M5 | Optional compact BERT comparison | Demonstrated improvement or documented negative result; CPU fallback |
| M6 | Reproducibility report | Versioned configuration, metrics, limitations, threat model |

## Research questions
1. Does a learned classifier outperform the rule baseline on unseen repositories?
2. How does abstention affect coverage and selective error?
3. Which categories suffer most from label ambiguity and domain shift?

## Architecture
Public issue snapshot -> redaction/deduplication -> reviewed labels -> train/validation/test split -> classifier -> review policy -> API/UI (planned).
Keep ingestion, modelling and presentation separate. Do not fetch live data in unit tests.

## Evaluation
Use repository-grouped and chronological splits where feasible; avoid duplicates crossing splits. Do not use issue labels, resolution metadata or future comments as features if unavailable at triage time. Report class support, macro F1, precision/recall, confusion matrix, coverage and selective error. Report uncertainty and failure cases; no invented metrics. Compare methods on identical test data.

## Risks
- Label noise: double-review a sample and document disagreements.
- Leakage: freeze split manifest before fitting preprocessing.
- Domain shift: hold out entire repositories.
- Sensitive public text: minimize collection, redact identifiers, never commit raw dumps.
- Prompt injection: treat issue text as untrusted; no execution or agent actions.
- Resource limits: CPU-first, optional transformer experiments.
- False security labels: human review; no automated remediation.

## Repository
- `supportlens/`: deterministic baseline and CLI
- `tests/`: offline unit tests
- `AGENTS.md`: engineering rules for Codex
- `SECURITY.md`: security policy
- `docs/decisions.md`: architecture decisions

## Definition of done
A change is complete only when its acceptance criteria are met, tests are run and results recorded, documentation matches behavior, and no credentials or private data are committed. This is an independent educational project, not affiliated with Ericsson or Axis.
