import pytest
from log_analyzer.reporter import generate_text_report

results = {
    "total_entries": 150,
    "log_levels": {
        "ERROR": 25,
        "WARNING": 35,
        "INFO": 70,
        "DEBUG": 20
    },
    "errors": {
        "Database connection failed": 12,
        "Authentication failed": 8
    },
    "warnings": {
        "Slow response": 10
    }
}
    
@pytest.fixture
def report_path(tmp_path):
    my_path = tmp_path / "report.txt"
    generate_text_report(results, my_path)
    return my_path

def test_report_creation(report_path):
    assert report_path.exists()
    assert "LOG ANALYSIS REPORT" in report_path.read_text()

def test_error_entries(report_path):
    assert str(results["log_levels"]["ERROR"]) in report_path.read_text()

def test_warning_entries(report_path):
    assert str(results["log_levels"]["WARNING"]) in report_path.read_text()

def test_messages(report_path):
    messages = ["Database connection failed", "Authentication failed", "Slow response"]
    assert all (item in report_path.read_text() for item in messages)
# generator expression combined with all(condition for item in iterable)

def test_total_entries(report_path):
    assert str(results["total_entries"]) in report_path.read_text()