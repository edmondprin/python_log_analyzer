import pytest
from log_analyzer.analyzer import count_log_levels, count_by_level, count_errors, count_warnings

# pytest --cov=log_analyzer --cov-report=term-missing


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


@pytest.mark.parametrize("entries,expected", [
    pytest.param(
        [
            {"level": "ERROR", "message": "Connection failed"},
            {"level": "INFO", "message": "Application started"},
            {"level": "ERROR", "message": "Database unavailable"},
            {"level": "WARNING", "message": "Low memory"},
         ],
        {
            "Connection failed": 1, 
            "Database unavailable": 1
            },
        id="mix-error-other-levels"
    )
])

def test_count_errors(entries,expected):
    assert count_errors(entries) == expected



@pytest.mark.parametrize("entries,expected", [
    pytest.param(
        [
            {"level": "WARNING", "message": "Low battery"},
        ],
        {
            "Low battery": 1
            },
        id="single-warning-entry"
    )
])

def test_count_warnings(entries, expected):
    assert count_warnings(entries) == expected


@pytest.mark.parametrize("entries,level,expected", [
    pytest.param(
        [
            {"level": "warning", "message": "turn off machine"},
            {"level": "critical", "message": "remove user"},
            {"level": "error", "message": "Update failed"},
        ],
        "error",
        {
            "Update failed": 1
        },
        id="error-entry-testing"
    ),
    pytest.param(
        [
            {"level": "debug", "message": "test added"},
            {"level": "debug", "message": "test added"},
            {"level": "error", "message": "Update failed"},
        ],
        "debug",
        {
            "test added": 2
        },
        id="debug-entry-testing"
        ),
    pytest.param(
        [
            {"level": "debug", "message": "test added"},
            {"level": "warning", "message": "reboot machine"},
            {"level": "error", "message": "Update failed"},
        ],
        "warning",
        {
            "reboot machine": 1
        },
        id="warning-entry-testing"
            ),
            pytest.param(
                    [
                        {"level": "ADMIN", "message": "Add user"},
                        {"level": "UNKNOWN", "message": "Unknown entry"},
                    ],
                    "error",
                    {},
                    id="no-matching-level"
                ),
                pytest.param(
                        # [{}] would generate KeyError
                        [],
                        "error",
                        {},
                        id="empty-input"
                    ),
                    pytest.param(
                        [
                            {"level": "Error", "message": "Backup failed"},
                            {"level": "ERROR", "message": "Update blocked"},
                            {"level": "error", "message": "Backup failed"},
                        ],
                        "error",
                        {
                            "Backup failed": 2,
                            "Update blocked": 1,
                            },
                        id="case-insensitive-level-matching"
                    )
])

def test_count_by_level(entries, level, expected):
    assert count_by_level(entries, level) == expected