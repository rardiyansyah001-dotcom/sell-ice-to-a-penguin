#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt (and prints it), then exits 0.
Deterministic: the same line on every run.
"""

import os

LINE = "Hand-chipped from a glacier with a waiting list \u2014 one cube, sir, and your whole iceberg is suddenly last season."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
