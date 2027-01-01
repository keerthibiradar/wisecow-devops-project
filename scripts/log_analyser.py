import sys
from collections import Counter


def main():
    if len(sys.argv) < 2:
        print("Usage: python log_analyser.py <logfile>")
        sys.exit(1)
    counts = Counter()
    with open(sys.argv[1], encoding="utf-8", errors="ignore") as log_file:
        for line in log_file:
            for level in ("ERROR", "WARN", "INFO"):
                if level in line:
                    counts[level] += 1
    for level in ("ERROR", "WARN", "INFO"):
        print(f"{level}: {counts[level]}")


if __name__ == "__main__":
    main()
