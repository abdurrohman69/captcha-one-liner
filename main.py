#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
and prints the same line to stdout. Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "You've clicked 31 squares, missed one 4-pixel bicycle, "
    "and just whispered 'please' to a checkbox. "
    "Congratulations, human: no robot begs this badly."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
