"""Application health check.

Checks whether the Wisecow app is up by making an HTTP request and
reporting the status code. Exits 0 when up, 1 when down, so it can be
used in scripts, cron jobs and CI.

Usage: python app_health.py [url]   (default http://localhost:8080/)
"""
import sys
import urllib.error
import urllib.request

DEFAULT_URL = "http://localhost:8080/"


def check(url, timeout=5):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    status = check(url)
    if status is not None and 200 <= status < 400:
        print(f"UP: {url} returned HTTP {status}")
        sys.exit(0)
    if status is not None:
        print(f"DOWN: {url} returned HTTP {status}")
    else:
        print(f"DOWN: {url} is unreachable")
    sys.exit(1)


if __name__ == "__main__":
    main()
