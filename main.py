#!/usr/bin/env python3
"""The Friday Ship Lie-Off — writes one original funny line to /output/entry.txt.

Python 3 stdlib only. Deterministic, no network, no secrets, reads nothing
outside the repo. ENTRY_OUTPUT overrides the output path for local testing.
The line must pass the gate: 1 to 140 characters, one line.
"""

import os

LINE = (
    "Friday me ships it, Monday me fixes it \u2014 we have agreed never to meet, "
    "and so far the arrangement has worked beautifully."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 chars"
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
