# The analyzer examines structured entries and extracts useful information.


VALID_LEVELS = {"INFO", "WARNING", "ERROR", "DEBUG"}
# set instead of list:
# set = Constant time - 0(1): The operation takes approximately the same amount of time regardless of the collection's size.
# list = Linear time: - O(n): The operation's work grows proportionally with the number of elements.
# set = hash-based lookup, particularly appropriate for membership validation (not maintaining an ordered sequence)

# Counts occurrences of each log level from raw log lines
def count_log_levels(logs):
    if not logs: # More idiomatic vs len(logs) == 0
        return {}
    log_dict = {}
    for log in logs:
        try:
            parts = log.split()
            status = parts[2]
            # status = log["level"].upper()
            if status in VALID_LEVELS:
                log_dict[status] = log_dict.get(status, 0) + 1
        except (IndexError, AttributeError):
            pass
    return log_dict

# Counts messages for a specified log level
def count_by_level(entries, level):
    count = {}
    for line in entries:
        if level.upper() == line["level"].upper():
            message = line["message"]
            count[message] = count.get(message, 0) + 1
    return count

# The wrapper should supply its own log level.
# Wrapper for error message statistics
def count_errors(entries):
    return count_by_level(entries, "error")

# Wrapper for warning message statistics
def count_warnings(entries):
    return count_by_level(entries, "warning")

if __name__ == "__main__": # pragma: no cover 
    pass