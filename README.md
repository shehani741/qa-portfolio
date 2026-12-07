# QA Portfolio – Test Automation

![Tests](https://github.com/shehani741/qa-portfolio/actions/workflows/tests.yml/badge.svg)

A hands-on portfolio project to build practical test automation skills with Python, pytest and CI/CD.

## Project 1: Network log parser with automated tests

A small Python tool that parses network element log lines such as:

```
2026-12-01 10:15:00 [ERROR] BTS-042: Link down on port 3
```

It extracts the timestamp, severity level, network element and message, counts entries by severity, and filters out failures (ERROR and CRITICAL).

### What the tests cover

The automated pytest suite has **10 tests**:

- **Positive tests**: valid log lines are parsed correctly
- **Negative tests** (parametrized): empty lines, garbage text, unknown severity levels, broken timestamps and empty messages are rejected
- **File-based test**: a log file containing a corrupted line is parsed and the bad line is skipped
- **Logic and edge cases**: counting by severity, filtering failures, and handling empty input without crashing

### CI pipeline

A GitHub Actions workflow runs the full test suite automatically on every push and pull request, so a broken change is caught within minutes.

## Tech stack

Python · pytest · Git · GitHub Actions

## How to run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Project structure

```
qa-portfolio/
├── log_parser.py              # the log parser
├── tests/
│   └── test_log_parser.py     # automated test suite
├── pytest.ini                 # pytest configuration
├── requirements.txt           # dependencies
└── .github/workflows/
    └── tests.yml              # CI pipeline
```

## What I learned

- Designing test cases beyond the "happy path": invalid input, corrupted data and edge cases
- Using parametrized tests to cover many inputs with less code
- Setting up and debugging a CI pipeline: the first workflow run failed because of a YAML indentation error in the trigger section, which I diagnosed from the GitHub Actions error annotation and fixed

## Next

Project 2: REST API testing with Postman and Python `requests`, added to the same CI pipeline.