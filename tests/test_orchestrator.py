# integration testing
# Path, /, write_text(), read_text() and .exists()
# .name .parent
# a Path object represents a location, not necessarily an existing file or directory.
# write_text() = create or overwrite.
# read_text() = retrieve existing content.
# nl -ba log_analyzer/orchestrator.py

from log_analyzer.orchestrator import run_analysis
import pytest

def test_run_analysis_txt_report(tmp_path):
    log_path = tmp_path / 'applications.log'
    # Defining a path doesn't create a file. write_text() would create it.
    log_path.write_text('''
        2024-10-06 08:15:00 ERROR Backup failed
        2024-10-06 08:16:40 INFO Restart required
    ''')
    output_dir = tmp_path / "report"
    run_analysis(log_path, "txt", output_dir)
    report_path = output_dir / "report.txt"
    report = report_path.read_text()
    # does not create a file. It requires the file to already exist.
    assert report == '''
LOG ANALYSIS REPORT
========================================

Total log entries: 2

LOG LEVEL SUMMARY
----------------------------------------
ERROR: 1
INFO: 1

ERROR DETAILS
========================================
Backup failed: 1

WARNING DETAILS
========================================
'''.strip()

# Why strip()? Python preserves the newline immediately after the opening triple quotes and the newline before the closing triple quotes.


def test_run_analysis_csv_report(tmp_path):
    log_path = tmp_path / 'applications.log'
    log_path.write_text('''
        2024-10-06 08:15:00 ERROR Backup failed
        2024-10-06 08:16:40 INFO Restart required
    ''')
    output_dir = tmp_path / "report"
    run_analysis(log_path, "csv", output_dir)
    report_path = output_dir / "report.csv"
    report = report_path.read_text().strip()
    # csv.writer() adds a newline after the last row
    assert report == '''
Category,Name,Count
Summary,Total entries,2
Log level,ERROR,1
Log level,INFO,1
Error,Backup failed,1
'''.strip()


def test_invalid_format():
    with pytest.raises(ValueError, match="Unsupported report format"):
        run_analysis("dummy_logs", "pdf", 'reports')

def test_missing_log_file(tmp_path):
    log_path = tmp_path / "missing.logs"
    output_dir = tmp_path / "report"
    with pytest.raises(FileNotFoundError):
        run_analysis(log_path, "txt", output_dir)


# simulate a situation where parse_log_file() returns None even though the input file can be opened.
# mocking a dependency.

def mock_parse_log_file(logs_path):
    return None

def test_unable_to_process_log_file(tmp_path, monkeypatch):
    temp_log = tmp_path / "logs"
    temp_log.write_text("2026-12-10 09:02:00 ERROR Backup failed")
    monkeypatch.setattr("log_analyzer.orchestrator.parse_log_file", mock_parse_log_file)
    with pytest.raises(ValueError, match="Unable to process log file"):
        run_analysis(temp_log, "csv", "test")