#!/usr/bin/env python3
"""Entry for make.fun: The Most Honest Warning Label for Humans.

Writes our one-line warning label for the box of a human being to
/output/entry.txt. Standard library only, fully deterministic: the same
single line is produced on every run, with no randomness or I/O beyond
the output file itself.
"""

import os

ENTRY = (
    "WARNING: Human. Contains unsolicited opinions, runs on caffeine "
    "and spite, and will ask 'are we there yet?' for your entire life. "
    "No refunds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
