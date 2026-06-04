from log_failure_agent import FailureAnalyzer


def test_detects_pytest_failure() -> None:
    text = "FAILED tests/test_api.py::test_login - AssertionError\nE assert 500 == 200"
    result = FailureAnalyzer().analyze_text(text)
    assert result.overall_severity == "medium"
    assert any(item.issue_type == "pytest_assertion_failure" for item in result.diagnoses)


def test_detects_nginx_upstream_failure() -> None:
    text = "2026/06/04 10:00:00 [error] upstream connection refused, 502 Bad Gateway"
    result = FailureAnalyzer().analyze_text(text)
    assert result.overall_severity == "high"
    assert any(item.issue_type == "nginx_upstream_failure" for item in result.diagnoses)

