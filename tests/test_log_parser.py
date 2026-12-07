import pytest
from log_parser import parse_line, parse_file, count_by_level, find_failures

VALID_LINE = "2026-12-01 10:15:00 [ERROR] BTS-042: Link down on port 3"


def test_parse_valid_line():
    assert parse_line(VALID_LINE) == {
        "timestamp": "2026-12-01 10:15:00",
        "level": "ERROR",
        "element": "BTS-042",
        "message": "Link down on port 3",
    }


@pytest.mark.parametrize("bad_line", [
    "",                                                    # empty line
    "random text",                                         # garbage
    "2026-12-01 10:15:00 [DEBUG] BTS-042: unknown level",  # unsupported level
    "2026-12-01 [ERROR] BTS-042: missing time",            # broken timestamp
    "2026-12-01 10:15:00 [ERROR] BTS-042:",                # empty message
])
def test_invalid_lines_return_none(bad_line):
    assert parse_line(bad_line) is None


def test_parse_file_skips_corrupted_lines(tmp_path):
    log_file = tmp_path / "network.log"
    log_file.write_text(
        "2026-12-01 10:00:00 [INFO] BTS-001: Cell started\n"
        "### corrupted line ###\n"
        "2026-12-01 10:05:00 [CRITICAL] BTS-002: Power failure\n",
        encoding="utf-8",
    )
    entries = parse_file(log_file)
    assert len(entries) == 2
    assert entries[1]["element"] == "BTS-002"


def test_count_by_level():
    entries = [
        parse_line("2026-12-01 10:00:00 [INFO] BTS-001: ok"),
        parse_line("2026-12-01 10:01:00 [ERROR] BTS-001: fail"),
        parse_line("2026-12-01 10:02:00 [ERROR] BTS-002: fail"),
    ]
    assert count_by_level(entries) == {"INFO": 1, "ERROR": 2}


def test_find_failures_returns_only_errors_and_criticals():
    entries = [
        parse_line("2026-12-01 10:00:00 [INFO] BTS-001: ok"),
        parse_line("2026-12-01 10:01:00 [WARNING] BTS-001: high temp"),
        parse_line("2026-12-01 10:02:00 [CRITICAL] BTS-002: down"),
    ]
    failures = find_failures(entries)
    assert len(failures) == 1
    assert failures[0]["level"] == "CRITICAL"


def test_empty_input():
    assert count_by_level([]) == {}
    assert find_failures([]) == []