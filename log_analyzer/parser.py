from datetime import date, time, datetime
from pathlib import Path

VALID_LEVELS = {"ERROR", "WARNING", "DEBUG", "INFO"}



def parse_log_entry(log):
    if not isinstance(log, str):
        return None
    try:
        parts = log.strip().split(maxsplit=3)
        if parts[2] in VALID_LEVELS:
            dt = datetime.combine(date.fromisoformat(parts[0]), time.fromisoformat(parts[1]))
            structured_entry = {
                "timestamp": dt.strftime("%Y-%m-%d %H:%M:%S"),
                "level": parts[2],
                "message": parts[3]
            }
        else:
            return None
        return structured_entry
    except (IndexError, ValueError, TypeError):
        return None



def parse_log_file(file_path):
    log_list = []
    try:
        with Path(file_path).open("r", encoding="utf-8") as file:
            for line in file:
                result = parse_log_entry(line)
                if result:
                    log_list.append(result)
        return log_list
    except (FileNotFoundError, PermissionError):
        return None

entries = [
    {"level": "ERROR", "message": "Connection timeout"},
    {"level": "INFO", "message": "Application started"},
    {"level": "ERROR", "message": "Database unavailable"},
    {"level": "ERROR", "message": "Connection timeout"},
]


def count_errors(entries):
    error_count = {}
    for line in entries:
        if line["level"].upper() == "ERROR":
            message = line["message"]
            error_count[message] = error_count.get(message, 0) + 1
    return error_count



entries2 = [
    {"level": "ERROR", "message": "Connection timeout"},
    {"level": "WARNING", "message": "Battery low"},
    {"level": "ERROR", "message": "Database unavailable"},
    {"level": "ERROR", "message": "Connection timeout"},
]


entries3 = [
    {"level": "WARNING", "message": "Low disk space"},
    {"level": "INFO", "message": "Application started"},
    {"level": "WARNING", "message": "Low disk space"},
    {"level": "WARNING", "message": "High memory usage"},
]

def count_warnings(entries):
    warning_count = {}
    for line in entries:
        if line["level"].upper() == "WARNING":
            message = line["message"]
            warning_count[message] = warning_count.get(message, 0) + 1
    return warning_count


if __name__ == "__main__": # pragma: no cover 
    
    # my_report = parse_log_file("/Users/edmondprin/Developer/log_analyzer/logs/application.log")
    # print(my_report)
    print(count_errors(entries))
    print(count_warnings(entries2))
    print(count_warnings(entries3))