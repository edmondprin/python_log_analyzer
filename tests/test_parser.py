import pytest
from log_analyzer.parser import parse_log_entry

# Parsing          |   Valid and invalid log entries 
# Wrappers	       |   ERROR and WARNING counting	  
# Generic analysis |   Counting by arbitrary level    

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

