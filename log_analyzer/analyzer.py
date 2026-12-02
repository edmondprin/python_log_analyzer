logs = [
    "2026-12-01 09:15:32 INFO Application started",
    "2026-12-01 09:16:10 WARNING Disk space low",
    "2026-12-01 09:17:22 ERROR Connection failed",
    "2026-12-01 09:18:05 ERROR Database unavailable",
    "2026-12-01 09:19:11 INFO Connection restored",
    "2026-12-01 09:20:45 ERROR Request timeout",
]


logs2 = []

logs3 = [
    "2026-12-01 09:15:32",
    "2026-12-01 09:16:10 DISK SPACE LOW",
    "2026-12-01 09:17:22 UNAVAILABLE",
]

logs4 = [None, 123, ""]

VALID_LEVELS = {"INFO", "WARNING", "ERROR", "DEBUG"}
# set instead of list:
# set = Constant time - 0(1): The operation takes approximately the same amount of time regardless of the collection's size.
# list = Linear time: - O(n): The operation's work grows proportionally with the number of elements.
# set = hash-based lookup, particularly appropriate for membership validation (not maintaining an ordered sequence)

def count_log_levels(logs):
    if not logs: # More idiomatic vs len(logs) == 0
        return {}
    log_dict = {}
    for log in logs:
        try:
            parts = log.split()
            status = parts[2]
            if status in VALID_LEVELS:
                log_dict[status] = log_dict.get(status, 0) + 1
        except (IndexError, AttributeError):
            pass
    return log_dict

if __name__ == "__main__":
    print(count_log_levels(logs))
    print(count_log_levels(logs2))
    print(count_log_levels(logs3))
    print(count_log_levels(logs4))
