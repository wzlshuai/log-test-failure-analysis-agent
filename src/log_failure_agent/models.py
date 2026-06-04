from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Diagnosis:
    issue_type: str
    severity: str
    confidence: float
    evidence: str
    likely_cause: str
    next_steps: list[str]
    fix_suggestions: list[str]


@dataclass(frozen=True)
class AnalysisResult:
    source: str
    summary: str
    diagnoses: list[Diagnosis]
    overall_severity: str

