#!/usr/bin/env python3
"""
HTTP Header Analyzer

This script sends an HTTP HEAD request to a specified URL and prints the response headers. If no scheme
is provided, it defaults to using http://. It uses only the Python standard library.

Usage:
    python http_header_analyzer.py https://example.com
    python http_header_analyzer.py example.com
"""
import sys
import urllib.request
import urllib.parse


def get_headers(url: str):
    """Send a HEAD request and return a list of (header, value) tuples."""
    request = urllib.request.Request(url, method="HEAD")
    with urllib.request.urlopen(request, timeout=10) as response:
        return response.getheaders()


def main():
    if len(sys.argv) != 2:
        print("Usage: python http_header_analyzer.py <url>")
        sys.exit(1)
    url = sys.argv[1]
    # Prepend scheme if missing
    if not urllib.parse.urlparse(url).scheme:
        url = "http://" + url
    try:
        headers = get_headers(url)
    except Exception as e:
        print(f"Failed to fetch headers from {url} - {e}")
        sys.exit(1)
    for name, value in headers:
        print(f"{name}: {value}")


if __name__ == "__main__":
    main()
