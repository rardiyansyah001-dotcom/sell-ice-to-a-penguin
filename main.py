#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt (and prints it), then exits 0.
Deterministic: the same line on every run.
"""

import os

LINE = "Sir, your iceberg is melting \u2014 this cube isn't: hand-chipped, numbered one of a hundred, guaranteed to outlast your neighbours, your rookery, and the sun itself."

def main() -> None:
    # Honour the harness output dir when the grader sets it, so the entry
    # lands where the sealed scorer reads it instead of a hardcoded path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
