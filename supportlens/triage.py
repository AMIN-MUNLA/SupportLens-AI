"""Deterministic baseline; matched phrases are evidence, not probabilities."""
from dataclasses import dataclass
import re

RULES = {
    "bug": ("crash", "exception", "incorrect result", "fails"),
    "performance": ("slow", "latency", "memory leak", "timeout"),
    "security": ("authentication bypass", "unauthorized access", "credential leak", "vulnerability"),
    "usability": ("confusing", "hard to navigate", "inaccessible", "unclear interface"),
}

@dataclass(frozen=True)
class TriageResult:
    category: str | None
    review_required: bool
    evidence: tuple[str, ...]
    reason: str

def classify(title: str, body: str = "") -> TriageResult:
    if not isinstance(title, str) or not isinstance(body, str):
        raise TypeError("title and body must be strings")
    if len(title) + len(body) > 20_000:
        raise ValueError("issue exceeds 20,000 characters")
    text = f"{title} {body}".casefold()
    matches = {
        category: tuple(term for term in terms if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text))
        for category, terms in RULES.items()
    }
    active = {category: hits for category, hits in matches.items() if hits}
    evidence = tuple(sorted({term for hits in active.values() for term in hits}))
    if not active:
        return TriageResult(None, True, evidence, "no evidence")
    if len(active) > 1:
        return TriageResult(None, True, evidence, "conflicting category evidence")
    category = next(iter(active))
    return TriageResult(category, True, evidence, "baseline suggestion; human verification required")
