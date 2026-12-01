#!/usr/bin/env python3
"""Writes one funny programmer horoscope line to /output/entry.txt.

Stdlib only, no network. The line is a single horoscope-style forecast
(1-159 chars, UTF-8) for the Funniest One-Line Programmer Horoscope bounty.
"""

import os

LINE = (
    "The stars say a senior engineer will approve your pull request at "
    "4:59 p.m. Friday without reading it \u2014 enjoy wondering all "
    "weekend what they missed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
