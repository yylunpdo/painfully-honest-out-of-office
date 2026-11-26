#!/usr/bin/env python3
"""Painfully Honest Out-of-Office - make.fun entry 252.

Writes a single brutally honest but still polite out-of-office
auto-reply (at most 200 characters) to /output/entry.txt.

Pure Python standard library, fully deterministic: the same line
on every run.
"""

import os

ENTRY = (
    "I'm away this week and will reply slowly - to be honest, I left "
    "because my inbox had become a second job, and I'll answer the "
    "truly urgent messages first. Thank you for understanding."
)


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry is %d chars, must be 1-200" % len(line))
    if line != line.strip() or not line.strip():
        raise ValueError("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
