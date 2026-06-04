from __future__ import annotations

from pathlib import Path

from .mock_llm import MockLLMSummarizer
from .models import AnalysisResult
from .rules import FailureRuleEngine


class FailureAnalyzer:
    def __init__(self) -> None:
        self.rules = FailureRuleEngine()
        self.summarizer = MockLLMSummarizer()

    def analyze_text(self, text: str, source: str = "inline") -> AnalysisResult:
        diagnoses = self.rules.diagnose(text)
        summary = self.summarizer.summarize(diagnoses)
        return AnalysisResult(
            source=source,
            summary=summary,
            diagnoses=diagnoses,
            overall_severity=self._overall_severity(diagnoses),
        )

    def analyze_file(self, path: str | Path) -> AnalysisResult:
        source = str(path)
        text = Path(path).read_text(encoding="utf-8")
        return self.analyze_text(text, source=source)

    @staticmethod
    def _overall_severity(diagnoses: list) -> str:
        if not diagnoses:
            return "unknown"
        rank = {"low": 1, "medium": 2, "high": 3}
        return max(diagnoses, key=lambda item: rank.get(item.severity, 0)).severity

