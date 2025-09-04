import sys
import argparse
from cookie_analyzer import most_active_cookies

def parse_args():
    # Define CLI arguments using argparse
    parser = argparse.ArgumentParser(description="Print most active cookie(s) for a UTC date")
    parser.add_argument("-f", "--file", required=True, help="path to log file")
    parser.add_argument("-d", "--date", required=True, help="Date in YYYY-MM-DD format")
    return parser.parse_args()

def main():
    args = parse_args()
    cookies = most_active_cookies(args.file, args.date)

    # Print nothing if empty:
    for cookie in cookies:
        sys.stdout.write(cookie + "\n")

if __name__ == "__main__":
    main()

