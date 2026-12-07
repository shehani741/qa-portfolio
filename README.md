# QA Portfolio – Test Automation & API Testing

![Tests](https://github.com/shehani741/qa-portfolio/actions/workflows/tests.yml/badge.svg)

Hands-on projects to build practical test automation skills with Python, pytest, Postman and CI/CD. All **22 automated tests** run in a GitHub Actions pipeline on every push.

## Project 1: Network log parser test suite

A Python tool that parses network element log lines such as `2026-12-01 10:15:00 [ERROR] BTS-042: Link down on port 3`, counts entries by severity and filters failures.

**10 automated tests** in `tests/test_log_parser.py`:
- Positive tests: valid log lines are parsed correctly
- Negative tests (parametrized): empty lines, garbage text, unknown levels, broken timestamps and empty messages are rejected
- File-based test: a corrupted line in a log file is skipped
- Logic and edge cases: counting by severity, filtering failures, empty input

## Project 2: REST API testing

Testing the public [JSONPlaceholder](https://jsonplaceholder.typicode.com) REST API.

**Postman:** a collection of 5 requests (GET, POST, PUT, DELETE and a 404 negative test) with test scripts checking status codes, response content and response time. Collection Runner result: **10 passed, 0 failed**.

**Python automation:** **12 automated tests** in `tests/test_api.py` using `requests` and pytest:
- GET single item, GET all items, filtering with query parameters
- POST (201 Created), PUT and DELETE
- Negative tests: missing and invalid IDs (404), unknown endpoint
- Response checks: JSON content type and response time

## CI pipeline

GitHub Actions runs the full suite on every push and pull request, so a broken change is caught within minutes.

## Tech stack

Python · pytest · requests · Postman · Git · GitHub Actions

## How to run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## What I learned

- Designing test cases beyond the happy path: invalid input, corrupted data, edge cases and negative API tests
- Testing REST APIs manually in Postman and automating the same checks in Python
- Setting up and debugging a CI pipeline: the first workflow run failed because of a YAML indentation error in the trigger section, which I diagnosed from the GitHub Actions error annotation and fixed