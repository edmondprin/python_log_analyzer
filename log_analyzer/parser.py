from datetime import date, time, datetime

log = "2026-12-01 09:15:32 ERROR Connection failed"
log2 = "2026-12-01 09:16:10 WARNING Disk space low"
log3 = "2026-12-01 09:16:10 CRITICAL Disk space low"
log4 = "2026-12-01 09:16:10 CRITICAL"
log4 = "2026-12-34 39:16:10 CRITICAL Mission abandoned"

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

if __name__ == "__main__": # pragma: no cover 

    print(parse_log_entry(log))
    print(parse_log_entry(log2))
    print(parse_log_entry(log3))
    print(parse_log_entry(log4))