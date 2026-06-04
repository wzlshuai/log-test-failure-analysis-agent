# Log / Test Failure Analysis Agent

A lightweight AI agent for log analysis, test failure diagnosis, root cause summarization, and fix suggestion generation.

This project is designed as an internship portfolio MVP for AI Agent, developer productivity, intelligent QA, AIOps, and DataEngineer Agent roles. It focuses on practical software engineering workflows instead of model training.

## Features

- Analyze local log files or pytest failure output.
- Detect common development and reliability issues:
  - Python application traceback / HTTP 500
  - Nginx upstream failure / HTTP 502
  - Redis timeout or connection failure
  - pytest assertion failure
  - port conflict
  - missing Python dependency
- Generate a concise root cause summary.
- Produce diagnosis records with severity, confidence, evidence, likely cause, next steps, and fix suggestions.
- Export `outputs/report.md`.
- Export `outputs/results.csv`.
- Run offline with deterministic rules and a mock LLM-style summarizer.

## Why This Project

Many AI Agent and developer productivity roles care about how LLMs can help engineers debug real failures. This MVP demonstrates a complete workflow:

1. Read a log or test failure file.
2. Match failure signatures.
3. Summarize likely root causes.
4. Suggest next investigation steps.
5. Generate a report that can be shared in an engineering workflow.

It connects naturally with CTFd deployment, command-line troubleshooting, plugin dependency debugging, and web platform maintenance experience.

## Quick Start

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python main.py --input examples/logs/mixed_failure.log --report outputs/report.md --csv outputs/results.csv
```

Run tests:

```bash
pytest
```

## Example Inputs

- `examples/logs/flask_error.log`
- `examples/logs/nginx_502.log`
- `examples/logs/pytest_failure.log`
- `examples/logs/redis_timeout.log`
- `examples/logs/mixed_failure.log`

## Example Output

```text
Detected 3 likely issue type(s): nginx_upstream_failure, redis_connectivity_issue, pytest_assertion_failure.
The highest severity is high. Prioritize reproducing the failure and validating the suggested fix path.
```

The generated Markdown report includes:

- issue type
- severity
- confidence
- evidence
- likely cause
- next steps
- fix suggestions

## Project Structure

```text
log-test-failure-analysis-agent/
  README.md
  main.py
  requirements.txt
  pyproject.toml
  examples/
    logs/
      flask_error.log
      mixed_failure.log
      nginx_502.log
      pytest_failure.log
      redis_timeout.log
  outputs/
    report.md
    results.csv
  src/
    log_failure_agent/
      analyzer.py
      cli.py
      mock_llm.py
      models.py
      report.py
      rules.py
  tests/
    test_analyzer.py
```

## Roadmap

- Add OpenAI / DeepSeek / Qwen API summarizer with environment variables.
- Add batch mode for multiple log files.
- Add Streamlit dashboard.
- Add CI failure log parsing.
- Add GitHub Actions workflow artifact analysis.
- Add timeline extraction and incident report templates.

## Resume Bullets

- Built a lightweight Log / Test Failure Analysis Agent in Python, supporting diagnosis of Flask 500 errors, Nginx 502 upstream failures, Redis connectivity issues, and pytest assertion failures from local logs.
- Implemented deterministic failure signature matching and an offline mock LLM-style summarizer to generate root cause summaries, next-step checklists, fix suggestions, Markdown reports, and CSV diagnosis results.

## Notes

This project does not claim production AIOps coverage or large-scale incident management. It is a practical MVP for demonstrating AI-assisted debugging and developer productivity workflow design.

