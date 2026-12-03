# from /Users/edmondprin/Developer/log_analyzer 
# run python3 -m pytest -v
# or python3 -m pytest -v tests/test_log_file.py

from log_analyzer.parser import parse_log_file
import pytest

@pytest.fixture
def sample_logs(tmp_path):
    logs = tmp_path / "application.log"
    logs.write_text("", encoding="utf-8")
    return logs

def test_empty_log_file(sample_logs):
    assert parse_log_file(sample_logs) == []

@pytest.fixture
def new_sample_logs(tmp_path):
    logs = tmp_path / "application.log"
    logs.write_text('''
    2024-10-06 08:25:00 INFO Timezone changed
    2024-10-06 08:32:45 ERROR Switch user
    2024-10-06 08:42:45 ADMIN Restart device
    ''',
    encoding="utf-8"
    )
    return logs

def test_mixed_logs(new_sample_logs):
    assert parse_log_file(new_sample_logs) == [{'timestamp': '2024-10-06 08:25:00', 'level': 'INFO', 'message': 'Timezone changed'},    {'timestamp': '2024-10-06 08:32:45', 'level': 'ERROR', 'message': 'Switch user'}]

@pytest.fixture 
def another_sample(tmp_path):
    logs = tmp_path / "application.log"
    logs.write_text('''
    2024-10-06 08:32:45 CRITICAL Switch user
2024-10-06 08:42:45 ADMIN Restart device
2024-10-06 08:54:00 ERROR''',
encoding="utf-8")
    return logs

def test_invalid_entries(another_sample):
    assert parse_log_file(another_sample) == []

def test_missing_file(tmp_path):
    missing_file = tmp_path / "missing.log"
    assert parse_log_file(missing_file) is None

def test_single_valid_entry(tmp_path):
    this_file = tmp_path / "logs.log"
    this_file.write_text("2026-08-12 09:15:00 ERROR Authentication failed", encoding="utf-8")
    assert parse_log_file(this_file) == [{"timestamp": "2026-08-12 09:15:00", "level": "ERROR", "message": "Authentication failed"}]