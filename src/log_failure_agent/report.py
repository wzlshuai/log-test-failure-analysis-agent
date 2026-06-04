from __future__ import annotations

import csv
from pathlib import Path

from .models import AnalysisResult


def write_markdown_report(result: AnalysisResult, output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Log / Test Failure Analysis Report",
        "",
        f"- Source: {result.source}",
        f"- Overall severity: {result.overall_severity}",
        f"- Diagnosis count: {len(result.diagnoses)}",
        "",
        "## Summary",
        "",
        result.summary,
        "",
        "## Diagnoses",
        "",
    ]

    if not result.diagnoses:
        lines.append("No known failure signature was matched.")
    else:
        for index, diagnosis in enumerate(result.diagnoses, start=1):
            lines.extend(
                [
                    f"### {index}. {diagnosis.issue_type}",
                    "",
                    f"- Severity: {diagnosis.severity}",
                    f"- Confidence: {diagnosis.confidence:.2f}",
                    f"- Evidence: {diagnosis.evidence}",
                    f"- Likely cause: {diagnosis.likely_cause}",
                    "",
                    "Next steps:",
                    "",
                ]
            )
            lines.extend(f"- {step}" for step in diagnosis.next_steps)
            lines.extend(["", "Fix suggestions:", ""])
            lines.extend(f"- {suggestion}" for suggestion in diagnosis.fix_suggestions)
            lines.append("")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_csv(result: AnalysisResult, output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["issue_type", "severity", "confidence", "evidence", "likely_cause"],
        )
        writer.writeheader()
        for diagnosis in result.diagnoses:
            writer.writerow(
                {
                    "issue_type": diagnosis.issue_type,
                    "severity": diagnosis.severity,
                    "confidence": diagnosis.confidence,
                    "evidence": diagnosis.evidence,
                    "likely_cause": diagnosis.likely_cause,
                }
            )

