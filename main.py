#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply entry.

Writes a single out-of-office auto-reply line to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR when set, else /output).
"""

import os
import re
import sys

LINE = (
    "I'm out of office, so your email was forwarded to my houseplant, "
    "which has exactly my authority in meetings, better listening skills, "
    "and thrives on being ignored, so please water it if urgent."
)


def check(line: str) -> None:
    """Gate self-check: 1-200 chars, non-blank, exactly one sentence."""
    if not line.strip():
        raise ValueError("line is blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, must be 1-200")
    sentences = len(re.findall(r"[.!?](?:\s|$)", line))
    if sentences != 1:
        raise ValueError(f"line has {sentences} sentences, must be exactly 1")


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and re-validate what actually landed on disk.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read().strip()
    check(written)
    if written != LINE:
        raise ValueError("written text does not match the intended line")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
