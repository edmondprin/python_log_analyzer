import pytest
from log_analyzer.parser import parse_log_entry, count_errors, count_warnings


@pytest.mark.parametrize("log, expected", [
    pytest.param(
        "2026-12-01 09:15:32 ERROR Connection failed", 
        {"timestamp": "2026-12-01 09:15:32", "level": "ERROR", "message": "Connection failed"},
        id="valid-error-entry"
        ),
     pytest.param(
        "2026-12-11 09:25:32 INFO Update software", 
        {"timestamp": "2026-12-11 09:25:32", "level": "INFO", "message": "Update software"},id="valid-info-entry"
        ),
     pytest.param(
        "2026-12-21 19:35:52 WARNING Disk space low", 
        {"timestamp": "2026-12-21 19:35:52", "level": "WARNING", "message": "Disk space low"},id="valid-warning-entry"
        ),
])

def test_valid_entries(log, expected):
    assert parse_log_entry(log) == expected


@pytest.mark.parametrize("logs,expected", [
    pytest.param(
        "2026-12-01 09:16:10 CRITICAL Restart required", 
        None,
        id="invalid-unknown-level"
        ),
    pytest.param(
        "2026-12-01 09:16:10 WARNING", 
        None,
        id="invalid-missing-message"
        ),
     pytest.param(
        "2026-12-01 CRITICAL Disk space low", 
        None,
        id="invalid-missing-time"
        ),
    pytest.param(
        "", 
        None,
        id="invalid-empty-str"
        ),
     pytest.param(
        123, 
        None,
        id="invalid-int-entry"
        ), 
     pytest.param(
        None, 
        None,
        id="invalid-None-entry"
        ),
     pytest.param(
        "2026-12-34 19:16:10 ERROR Failure", 
        None,
        id="invalid-malformed-date"),
     pytest.param(
        "2026-12-04 39:16:10 ERROR Failure", 
        None,
        id="invalid-malformed-time"
        ),
    pytest.param(
        "2026-12-04 08:00:00", 
        None,
        id="invalid-missing-level+message"
        )
])

def test_invalid_input(logs, expected):
    assert parse_log_entry(logs) == expected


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
    ),
    pytest.param(    
        [
            {'level': 'error', 'message': 'Connection failed'},
            {'level': 'error', 'message': 'Connection failed'},
            {'level': 'error', 'message': 'Connection failed'},
            {'level': 'error', 'message': 'Connection failed'},
         ],
         {
            'Connection failed': 4
         },
         id="multiple_occurences_error"
    ),
    pytest.param(
        [
            {"level": "error", "message": "Backup failed"}, 
            {"level": "error", "message": "Restart cancelled"}, 
            {"level": "error", "message": "Update stopped"}, 
            {"level": "error", "message": "App crashed"},
            ],
        {
            "Backup failed": 1, 
            "Restart cancelled": 1, 
            "Update stopped": 1, 
            "App crashed": 1
            },
        id="different-error-messages"
    ),
    pytest.param(
        [
            {"level": "INFO", "message": "Back up today"}, 
            {"level": "WARNING", "message": "Low device storage"}, 
            {"level": "INFO", "message": "macOS27 available"},
            ],
        {},
        id="info/warning-levels-only"
    ),
    pytest.param(
        [],
        {},
        id="empty-list"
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
    ),
    pytest.param(
        [
            {"level": "WARNING", "message": "Connect to power"},
            {"level": "ERROR", "message": "App crashed"},
            {"level": "INFO", "message": "User added"},
            {"level": "WARNING", "message": "Device too hot"},
        ],
        {
            "Connect to power": 1, 
            "Device too hot": 1,
         },
        id="mix-warning-other-levels"
    ),
    pytest.param(
        [
            {"level": "INFO", "message": "User added"},
            {"level": "DEBUG", "message": "Test added"},
            {"level": "ERROR", "message": "Reboot cancelled"},
            {"level": "DEBUG", "message": "Pytest file created"},
        ],
        {},
        id="no-warning-entry"
    ),
    pytest.param(
        [
            {"level": "warning", "message": "Device too hot"},
            {"level": "warning", "message": "Battery too low"},
            {"level": "warning", "message": "Device too hot"},
            {"level": "warning", "message": "Battery too low"},
            {"level": "warning", "message": "Device too hot"},
            {"level": "warning", "message": "Device too hot"},
        ],
        {
            "Device too hot": 4,
            "Battery too low": 2,
        },
        id="several-occurrences-messages"
    )
])

def test_count_warning(entries, expected):
    assert count_warnings(entries) == expected