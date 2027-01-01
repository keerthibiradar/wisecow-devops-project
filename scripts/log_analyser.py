"""Log analyser.

Counts ERROR/WARN/INFO entries, 404 responses, the most requested
pages and the most frequent client IP addresses in a log file.

Usage: python log_analyser.py <logfile>
"""
import re
import sys
from collections import Counter

IP_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
REQUEST_PATTERN = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)')
STATUS_PATTERN = re.compile(r'"\s+(\d{3})\b')


def main():
    if len(sys.argv) < 2:
        print("Usage: python log_analyser.py <logfile>")
        sys.exit(1)

    levels = Counter()
    status_codes = Counter()
    pages = Counter()
    ips = Counter()
    total = 0

    with open(sys.argv[1], encoding="utf-8", errors="ignore") as log_file:
        for line in log_file:
            total += 1
            for level in ("ERROR", "WARN", "INFO"):
                if level in line:
                    levels[level] += 1
            status = STATUS_PATTERN.search(line)
            if status:
                status_codes[status.group(1)] += 1
            elif " 404 " in line or line.rstrip().endswith("404"):
                status_codes["404"] += 1
            request = REQUEST_PATTERN.search(line)
            if request:
                pages[request.group(1)] += 1
            ip = IP_PATTERN.search(line)
            if ip:
                ips[ip.group(0)] += 1

    print(f"Total lines: {total}")
    for level in ("ERROR", "WARN", "INFO"):
        print(f"{level}: {levels[level]}")
    print(f"404 responses: {status_codes['404']}")
    if status_codes:
        print("Status codes:")
        for code, count in status_codes.most_common():
            print(f"  {code}: {count}")
    print("Most requested pages:")
    for page, count in pages.most_common(10):
        print(f"  {page}: {count}")
    print("Most frequent IP addresses:")
    for ip, count in ips.most_common(10):
        print(f"  {ip}: {count}")


if __name__ == "__main__":
    main()
