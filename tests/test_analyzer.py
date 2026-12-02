import pytest
from log_analyzer.analyzer import count_log_levels

# pytest --cov=log_count --cov-report=term-missing

@pytest.mark.parametrize("logs,expected", [
    ([], {}),
    ( [
        "2026-12-01 09:15:32 CRITICAL Application started"
        ], {}),
    ([
        "2026-12-01 09:15:32",
    "2026-12-01 09:16:10 DISK SPACE LOW",
    "2026-12-01 09:17:22 UNAVAILABLE",
    ], {})
])

def test_invalid_log_entries(logs, expected):
    assert count_log_levels(logs) == expected


@pytest.mark.parametrize("logs, expected", [
    ([
    "2026-12-01 09:15:32 INFO Application started",
    "2026-12-01 09:16:10 WARNING Disk space low",
    "2026-12-01 09:17:22 ERROR Connection failed",
    "2026-12-01 09:18:05 ERROR Database unavailable",
    "2026-12-01 09:19:11 INFO Connection restored",
    "2026-12-01 09:20:45 ERROR Request timeout",
], {'INFO': 2, 'WARNING': 1, 'ERROR': 3}),
    ([
    "2026-12-01 09:15:32 INFO Application started",
    "2026-12-01 09:16:10 CRITICAL Disk space low",
    "2026-12-01 09:17:22 DEBUG Connection failed",
    "2026-12-01 09:18:05 BUG Database unavailable",
    "2026-12-01 09:19:11 BUG Connection restored",
    "2026-12-01 09:20:45 BUG Request timeout",
], {"INFO": 1, "DEBUG": 1}),
([
    "2026-12-01 09:15:32 INFO Application started",
    "2026-12-01 09:16:10",
    "2026-12-01 09:17:22 ERROR Connection failed",
    "INVALID",
    "2026-12-01 09:18:05 WARNING Disk space low",
], {"INFO": 1, "ERROR": 1, "WARNING": 1})
])

def test_count_valid_log_levels(logs, expected):
    assert count_log_levels(logs) == expected


@pytest.mark.parametrize("logs, expected", [
    pytest.param([], {}, id="empty-input"),
    pytest.param(
        ["2026-12-01 09:15:32 CRITICAL Application started"],
        {},
        id="unknown-severity"
    ),
    pytest.param(
        ["2026-12-01 09:15:32"],
        {},
        id="missing-severity"
    ),
])
def test_invalid_log_entries_param(logs, expected):
    assert count_log_levels(logs) == expected


'''
test_normal_entries()
test_empty_logs()
test_unknown_log_levels()
test_malformed_entries()
test_mixed_valid_and_invalid_entries()
'''