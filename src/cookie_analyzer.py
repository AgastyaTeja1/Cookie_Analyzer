from collections import defaultdict
from datetime import datetime, date as date_cls

def cookie_analyzer(filename):
    # Builds a nested dict: {date: {time: [cookies]}}
    # This is mainly a helper to see how cookies are distributed by timestamp
    cookies = defaultdict(lambda: defaultdict(list))

    with open(filename, "r") as f:
        # Skip header line
        next(f)
        for line in f:
            cookie, timestamp = line.strip().split(",")
            dt = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            date = dt.date().isoformat()
            time = dt.time().isoformat(timespec="seconds")

            cookies[date][time].append(cookie)
    
    return cookies

def most_active_cookies(filename: str, day: str):
    target = day  # 'YYYY-MM-DD'
    counts = defaultdict(int)
    found_any = False

    with open(filename, "r", encoding="utf-8") as f:
        header = next(f, "")
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            cookie, ts = [x.strip() for x in line.split(",", 1)]
            dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            d = dt.date().isoformat()

            if d == target:
                found_any = True
                counts[cookie] += 1
            elif found_any:
                break

    if not counts:
        return []

    maxc = max(counts.values())
    # Return all cookies with the maximum frequency
    return [c for c, n in counts.items() if n == maxc]

