# Cookie Analyzer

## Overview
This tool identifies the **most active cookie(s)** on a given UTC date from a cookie log file. 

- Input: CSV log file (`cookie,timestamp`)
- Output: Most active cookie(s) on the given date (one per line)
- Handles ties by printing all tied cookies
- Exits silently (no output) if no cookies exist for the given date
- Optimized for logs sorted by timestamp (descending)

---

## Usage
From the project root:

```bash
python main.py -f <path_to_log.csv> -d YYYY-MM-DD
```
Or via the Makefile:

```bash
# Run with today’s date (default)
make run

# Run with a specific date
make run DATE=2018-12-09
```

## Example
Input (test_log.csv):

```makefile
cookie,timestamp
AtY0laUfhglK3lC7,2018-12-09T14:19:00+00:00
SAZuXPGUrfbcn5UA,2018-12-09T10:13:00+00:00
5UAVanZf6UtGyKVS,2018-12-09T07:25:00+00:00
AtY0laUfhglK3lC7,2018-12-09T06:19:00+00:00
```

Command:
```bash
python main.py -f test_log.csv -d 2018-12-09
```

Output:
```nginx
AtY0laUfhglK3lC7
```

## Features
- **Correctness:** Implements frequency-based counting of cookies per date

- **Tie Handling:** Prints all cookies tied for max frequency

- **Efficiency:** Stops scanning once it leaves the date block (since logs are sorted)

- **Robustness:** Handles empty lines and varying whitespace

## Project Structure
```bash
Cookie Assessment/
├── Makefile
├── README.md
├── src/
│   ├── main.py              # CLI entrypoint
│   ├── cookie_analyzer.py   # Core logic (most_active_cookies)
│   └── test_log.csv         # Sample log file
└── test/
    └── test_cookie_analyzer.py # Unit tests
```

## Makefile Commands
- make run → run analyzer on src/test_log.csv with today’s date
- make run DATE=2018-12-09 → run analyzer for a specific date

## Testing
Run the test suite:
```bash
pytest
```
Included tests:

- **Single winner** (one cookie clearly most frequent)

- **Tie case** (multiple cookies tied for top frequency)

- **No match** (empty result)

- **Early exit** (ensure scanning stops after date block)

- **Integration test** (end-to-end CLI check)

## Complexity
- **Time:** O(n) over relevant portion of file

- **Space:** O(m) for counts of cookies in one day (m = #unique cookies that day)

## Assumptions
- Input CSV has header cookie,timestamp

- Timestamps are in UTC and sorted descending

- File is UTF-8 encoded