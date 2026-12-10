from log_analyzer.parser import parse_log_file
from log_analyzer.analyzer import count_log_levels, count_errors, count_warnings
from log_analyzer.reporter import generate_text_report, generate_csv_report
from pathlib import Path

#  objective is to reuse the higher-level functions.

# 1. Read raw log lines for count_log_levels().
# 2. Call parse_log_file() for structured entries.
# 3. Pass the appropriate results to the analyzer and reporter.

def run_analysis(logs_path, report_format, output_dir):
    
    if report_format.lower() not in ("csv", "txt"):
        raise ValueError("Unsupported report format")

        
    filename = "report.txt" if report_format.lower() == "txt" else "report.csv"
    output_path = Path(output_dir) / filename
    Path(output_dir).mkdir(parents=True, exist_ok=True)
# parents=True: Creates missing parent directories if necessary.
# exist_ok=True: Doesn't raise an error if the directory already exists.

    with open(logs_path, "r", encoding="utf-8") as file:
        content = file.readlines()
        entries = parse_log_file(logs_path)
        if entries is None:
            raise ValueError("Unable to process log file")
        log_levels = count_log_levels(content)
        errors_details = count_errors(entries)
        warnings_details = count_warnings(entries)
        total_entries = len(entries)
        results = {
        "total_entries": total_entries,
        "log_levels": log_levels,
        "errors": errors_details,
        "warnings": warnings_details
        }

        
    if report_format.lower() == "csv":
        generate_csv_report(results, output_path)
    elif report_format.lower() == "txt":
        generate_text_report(results, output_path)
    print(f"Report completed successfully.\nLocation: {output_path}")


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    logs_path = project_root / "logs" / "application.log"
    output_dir = project_root / "results"

    run_analysis(logs_path, "csv", output_dir)