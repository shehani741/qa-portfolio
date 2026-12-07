import re
from collections import Counter

LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>INFO|WARNING|ERROR|CRITICAL)\] "
    r"(?P<element>[\w-]+): (?P<message>.+)$"
)


def parse_line(line):
    """Parse one log line into a dictionary. Return None if the line is invalid."""
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    return match.groupdict()


def parse_file(path):
    """Parse a whole log file, skipping corrupted lines."""
    entries = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            entry = parse_line(line)
            if entry is not None:
                entries.append(entry)
    return entries


def count_by_level(entries):
    """Count entries per severity level."""
    return dict(Counter(e["level"] for e in entries))


def find_failures(entries):
    """Return only ERROR and CRITICAL entries."""
    return [e for e in entries if e["level"] in ("ERROR", "CRITICAL")]