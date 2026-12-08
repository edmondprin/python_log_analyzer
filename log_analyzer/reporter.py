import csv
# No need to return anything as functions writes the files directly to disk.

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

# We'll progressively append report sections and eventually combine everything into one string using "\n".join(report).
def generate_text_report(results, output_path):
    '''Generate human-readable text report'''
    report = [
    "LOG ANALYSIS REPORT",
    "=" * 40,
    "",
    f"Total log entries: {results['total_entries']}",
    "",
    "LOG LEVEL SUMMARY",
    "-" * 40,
    ]

    for level, count in results["log_levels"].items():
        report.append(f"{level}: {count}")

    report.append("")

    report.extend(["ERROR DETAILS", "=" * 40])

    for message, count in results["errors"].items():
        report.append(f"{message}: {count}")

    report.append("")

    report.extend(["WARNING DETAILS", "=" * 40])

    for message, count in results["warnings"].items():
        report.append(f"{message}: {count}")

    report_content = "\n".join(report)

    with open(output_path, "w") as file:
        file.write(report_content)

# writerow() accepts an iterable.
# The values are written as separate CSV columns.

def generate_csv_report(results, output_path):
    '''Generate a structured CSV report'''
    with open(output_path, "w", newline="") as file:
        headers = ["Category", "Name", "Count"]
        writer = csv.writer(file)
        writer.writerow(headers)

        rows = ["Summary", "Total entries", results["total_entries"]]


        writer.writerow(rows)

        
        for level, count in results["log_levels"].items():
            writer.writerow(['Log level',level,count])

        for message, count in results["errors"].items():
            writer.writerow(["Error",message,count])

        for message, count in results["warnings"].items():
            writer.writerow(["Warning",message,count])


generate_csv_report(results, "test.csv")