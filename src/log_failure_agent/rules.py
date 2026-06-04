from __future__ import annotations

import re

from .models import Diagnosis


class FailureRuleEngine:
    """Deterministic diagnosis rules for common development failures."""

    def __init__(self) -> None:
        self._rules: list[tuple[re.Pattern[str], Diagnosis]] = [
            (
                re.compile(r"Traceback \(most recent call last\)|500 Internal Server Error", re.IGNORECASE),
                Diagnosis(
                    issue_type="python_application_error",
                    severity="high",
                    confidence=0.82,
                    evidence="Python traceback or HTTP 500 error was detected.",
                    likely_cause="The application raised an unhandled exception during request handling.",
                    next_steps=[
                        "Find the first application frame in the traceback.",
                        "Reproduce the request with the same input payload.",
                        "Check whether input validation or exception handling is missing.",
                    ],
                    fix_suggestions=[
                        "Add targeted exception handling around the failing code path.",
                        "Add regression tests for the failing input.",
                        "Log request IDs and relevant sanitized context for future debugging.",
                    ],
                ),
            ),
            (
                re.compile(r"502 Bad Gateway|upstream.*(failed|unavailable|connection refused)", re.IGNORECASE),
                Diagnosis(
                    issue_type="nginx_upstream_failure",
                    severity="high",
                    confidence=0.86,
                    evidence="Nginx upstream failure or 502 response was detected.",
                    likely_cause="The reverse proxy cannot reach the backend service or the backend crashed.",
                    next_steps=[
                        "Check whether the backend process is running.",
                        "Verify upstream host and port configuration.",
                        "Inspect backend logs around the same timestamp.",
                    ],
                    fix_suggestions=[
                        "Restart the backend service after confirming the root cause.",
                        "Fix upstream server configuration or port mismatch.",
                        "Add health checks and alerting for backend availability.",
                    ],
                ),
            ),
            (
                re.compile(r"redis.*(timeout|connection refused|connection reset)|TimeoutError.*redis", re.IGNORECASE),
                Diagnosis(
                    issue_type="redis_connectivity_issue",
                    severity="medium",
                    confidence=0.78,
                    evidence="Redis timeout or connection failure was detected.",
                    likely_cause="The application cannot connect to Redis or Redis is responding too slowly.",
                    next_steps=[
                        "Check Redis process status and network reachability.",
                        "Verify Redis host, port, password, and database index.",
                        "Review recent traffic spikes or slow commands.",
                    ],
                    fix_suggestions=[
                        "Set explicit Redis connection timeouts and retries.",
                        "Add fallback behavior for cache misses or cache downtime.",
                        "Monitor Redis latency and memory usage.",
                    ],
                ),
            ),
            (
                re.compile(r"AssertionError|E\s+assert\s+|FAILED .*::", re.IGNORECASE),
                Diagnosis(
                    issue_type="pytest_assertion_failure",
                    severity="medium",
                    confidence=0.8,
                    evidence="pytest assertion failure was detected.",
                    likely_cause="The actual behavior differs from the expected test assertion.",
                    next_steps=[
                        "Compare expected and actual values in the failed assertion.",
                        "Identify whether the test expectation or implementation changed.",
                        "Run the single failed test with verbose output.",
                    ],
                    fix_suggestions=[
                        "Add a focused regression test after fixing the behavior.",
                        "Update fixtures if test data is stale.",
                        "Keep the assertion message explicit for future debugging.",
                    ],
                ),
            ),
            (
                re.compile(r"Address already in use|EADDRINUSE|Only one usage of each socket address", re.IGNORECASE),
                Diagnosis(
                    issue_type="port_conflict",
                    severity="medium",
                    confidence=0.9,
                    evidence="Port already in use was detected.",
                    likely_cause="Another process is already listening on the configured port.",
                    next_steps=[
                        "Find the process currently listening on the port.",
                        "Decide whether to stop it or change the application port.",
                    ],
                    fix_suggestions=[
                        "Make the port configurable via environment variable.",
                        "Document local development port requirements.",
                    ],
                ),
            ),
            (
                re.compile(r"ModuleNotFoundError|ImportError|No module named", re.IGNORECASE),
                Diagnosis(
                    issue_type="missing_dependency",
                    severity="low",
                    confidence=0.88,
                    evidence="Missing Python dependency was detected.",
                    likely_cause="The runtime environment does not include a required package.",
                    next_steps=[
                        "Check the missing module name.",
                        "Verify the active virtual environment.",
                        "Compare installed packages with requirements.txt.",
                    ],
                    fix_suggestions=[
                        "Install dependencies with pip install -r requirements.txt.",
                        "Add the missing package to requirements.txt or pyproject.toml.",
                        "Document virtual environment setup in README.",
                    ],
                ),
            ),
        ]

    def diagnose(self, text: str) -> list[Diagnosis]:
        diagnoses: list[Diagnosis] = []
        seen: set[str] = set()
        for pattern, diagnosis in self._rules:
            if pattern.search(text) and diagnosis.issue_type not in seen:
                diagnoses.append(diagnosis)
                seen.add(diagnosis.issue_type)
        return diagnoses

