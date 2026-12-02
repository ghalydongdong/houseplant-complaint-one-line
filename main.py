#!/usr/bin/env python3
"""Entry for make.fun's "The Houseplant's Complaint, One Line".

Writes the one-line complaint to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 97 characters / 18 words, inside the
brief's 1-140 character and at-most-20-words limits.
"""

import os

ENTRY = (
    "Day seven, no water, and my leaves just signed a lease on the "
    "windowsill. I'm moving out Tuesday."
)


def write_entry(text: str, out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
