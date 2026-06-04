from __future__ import annotations

from .models import Diagnosis


class MockLLMSummarizer:
    """Offline summarizer that turns diagnoses into a concise incident summary."""

    def summarize(self, diagnoses: list[Diagnosis]) -> str:
        if not diagnoses:
            return (
                "No known failure signature was matched. Manual review is recommended, "
                "starting from timestamps, error level lines, and recent code changes."
            )

        issue_names = ", ".join(diagnosis.issue_type for diagnosis in diagnoses)
        highest = _highest_severity(diagnoses)
        return (
            f"Detected {len(diagnoses)} likely issue type(s): {issue_names}. "
            f"The highest severity is {highest}. Prioritize reproducing the failure and validating the suggested fix path."
        )


def _highest_severity(diagnoses: list[Diagnosis]) -> str:
    rank = {"low": 1, "medium": 2, "high": 3}
    return max(diagnoses, key=lambda item: rank.get(item.severity, 0)).severity

