"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set). Stdlib only: no network, no model calls, no randomness, no clock.
Deterministic: the same line every run.
"""

import os

# Revision: new scene, image and punch. The draft's punch ("the only cube
# your neighbours don't own yet") was a flat status claim — it explains the
# scarcity instead of landing a laugh. The final keeps the scarcity setup
# (small-batch, hand-chipped, numbered) but turns on a silly luxury image:
# the ice arrives served, with a tiny cocktail umbrella, because even a
# penguin deserves a holiday. Different angle (hospitality/luxury vs
# ownership), different image (tiny umbrella vs neighbours), punch in the
# last few words. No snow, cold or fish joke anywhere.
SETUP = "Forget the free ice under your feet \u2014 this is small-batch glacier ice, hand-chipped, numbered, "
PUNCHLINE = "and served with a tiny umbrella, because even a penguin deserves a holiday."

LINE = SETUP + PUNCHLINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
