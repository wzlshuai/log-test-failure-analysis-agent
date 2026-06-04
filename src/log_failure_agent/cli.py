from __future__ import annotations

import argparse

from .analyzer import FailureAnalyzer
from .report import write_csv, write_markdown_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Analyze logs or pytest failure output.")
    parser.add_argument("--input", required=True, help="Path to a log or test failure text file.")
    parser.add_argument("--report", default="outputs/report.md", help="Markdown report output path.")
    parser.add_argument("--csv", default="outputs/results.csv", help="CSV diagnosis output path.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    result = FailureAnalyzer().analyze_file(args.input)
    write_markdown_report(result, args.report)
    write_csv(result, args.csv)
    print(f"Analysis complete: {args.report}")
    print(f"CSV results: {args.csv}")
    print(f"Overall severity: {result.overall_severity}")


if __name__ == "__main__":
    main()

