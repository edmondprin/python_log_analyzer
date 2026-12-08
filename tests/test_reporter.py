import pytest
import csv 
from log_analyzer.reporter import generate_text_report, generate_csv_report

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

# Here the fixture returns a Path object, not the report contents.
@pytest.fixture
def csv_report(tmp_path):
    report_path = tmp_path / "report.csv"
    generate_csv_report(results, report_path)
    return report_path

def test_creation_csv_report(csv_report):
    assert csv_report.exists()
    assert "Category,Name,Count" in csv_report.read_text()

def test_structured_row(csv_report):
    with open(csv_report, newline="") as file:
        reader = list(csv.reader(file)) # csv.reader() is an iterator. list conversion into a reusable collection so that both assertions can search the entire CSV independently
        assert ["Summary", "Total entries", "150"] in reader 
        assert ["Log level", "ERROR", "25"] in reader
        assert ["Log level", "WARNING", "35"] in reader
        assert ["Log level", "INFO", "70"] in reader
        assert ["Log level", "DEBUG", "20"] in reader
        assert ["Error", "Database connection failed", "12"] in reader
        assert ["Error", "Authentication failed", "8"] in reader
        assert ["Warning", "Slow response", "10"] in reader

