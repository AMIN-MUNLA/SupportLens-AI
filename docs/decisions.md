# Architecture decision log
## ADR-001: CPU-first deterministic baseline
Accepted. Use Python standard library and explicit evidence rules to establish a runnable reference before introducing ML. Trade-off: weak linguistic generalization; not a measured model.
## ADR-002: Human review on uncertainty
Accepted. Abstain on ties or absent evidence. Never interpret rule counts as probabilities.
## ADR-003: Dataset boundaries
Accepted. M0 uses synthetic test strings only. M1 must document provenance, licensing, redaction and split design before real data is persisted.
