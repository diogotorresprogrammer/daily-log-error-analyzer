from pathlib import Path
from datetime import datetime


def count_error_lines(log_path: str) -> int:
    path = Path(log_path)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    count = 0
    by_day_dict = {}

    for line in lines:
        parts = line.split(" - ")
        # removed the split item count so that the try catch has something to catch
        try:

            timestamp = parts[0]
            # extracting the date in correct formatting
            # the exception will happen here when trying to convert random string as date
            date_str = datetime.strptime(
                timestamp, "%Y-%m-%d %H:%M:%S").date().isoformat()
        except:
            continue

        if "ERROR" in parts[1]:
            count += 1
            # AI chose the get, i'd probably just use an old school if detection, but this is cleaner
            #if date_str in by_day_dict.keys:
            by_day_dict[date_str] = by_day_dict.get(date_str, 0) + 1

    return count, by_day_dict
