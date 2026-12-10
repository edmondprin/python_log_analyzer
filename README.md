# Python Log Analyzer

A Python-based log analysis tool that parses application log files, identifies log levels, analyzes errors and warnings, and generates structured TXT and CSV reports.

## Project Overview

This project was developed to practice Python programming, modular design, file handling, data analysis, and automated testing with pytest.

The application processes log files, extracts structured information, calculates log-level statistics, and generates reports.

## Features

- Parse individual log entries and complete log files.
- Validate timestamps and log severity levels.
- Count INFO, WARNING, ERROR, and DEBUG entries.
- Identify and count recurring error and warning messages.
- Generate TXT and CSV reports.
- Handle invalid entries and missing input files.
- Automated unit and integration testing with pytest.
- Continuous integration using GitHub Actions.

## Project Structure

```text
python_log_analyzer/
├── .github/
│   └── workflows/
│       └── tests.yml
├── log_analyzer/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── orchestrator.py
│   ├── parser.py
│   └── reporter.py
├── logs/
│   └── application.log
├── tests/
│   ├── test_analyzer.py
│   ├── test_log_file.py
│   ├── test_orchestrator.py
│   ├── test_parser.py
│   └── test_reporter.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10+
- pytest 9.0.0
- pytest-cov 7.1.0

## Installation

Clone the repository:

```bash
git clone https://github.com/edmondprin/python_log_analyzer.git
cd python_log_analyzer
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Running the Application

From the project root:

```bash
python3 -m log_analyzer.orchestrator
```

The default configuration processes `logs/application.log` and generates a CSV report in the `results/` directory.

The orchestrator also supports TXT report generation.

## Running Tests

Run the complete test suite:

```bash
python3 -m pytest -v
```

Run tests with coverage:

```bash
python3 -m pytest --cov=log_analyzer --cov-report=term-missing
```

## Test Results

Current test suite:

- 45 passing tests.
- 96% overall statement coverage.
- 100% coverage in analyzer, parser, and reporter modules.

## Continuous Integration

GitHub Actions automatically runs the pytest test suite when code is pushed to the `main` branch or when a pull request targets `main`.

This provides automated verification of the application following code changes.

## Technologies

- Python
- pathlib
- pytest
- pytest-cov
- Git and GitHub
- GitHub Actions

---

**Author:** Edmond Prin

**Repository:** https://github.com/edmondprin/python_log_analyzer