#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt (and prints it), then exits 0.
Deterministic: the same line on every run.
"""

import os

LINE = "Honestly, sir, don't buy it \u2014 your iceberg is perfectly adequate, and this ten-thousand-year-old cube is only for penguins who find adequate deeply embarrassing."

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
