from datetime import date, time, datetime
from pathlib import Path

# The parser transforms raw log data into structured entries.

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




