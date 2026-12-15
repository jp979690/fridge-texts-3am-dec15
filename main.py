#!/usr/bin/env python3
"""The one line a fridge texts its owner at 3 a.m.

Dry, needy, and observant: the fridge has watched the same
stare into the same leftovers every night this week, and it
has notes. The cheese gets the last word. Inside the
160-character gate.
"""

import os

LIMIT = 160  # the competition gate, in characters
LINE = (
    "3 a.m., staring into me again like the leftovers changed "
    "their minds. They haven't. The cheese sends its regards."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
