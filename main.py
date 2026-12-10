#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 200 characters) to /output/entry.txt.

The excuse:
    I got stuck behind a funeral procession for a goldfish and
    it felt rude to overtake.

Why it works: it skips the tired traffic/alarm template entirely
and lands on a specific, surprising image - a slow, solemn
procession for a pet the size of a thumb - made funnier by the
speaker's deadpan politeness. Nobody overtakes a funeral, not
even one for a goldfish. The humour comes from treating a
trivial event with full ceremonial gravity, and from the
speaker blaming etiquette instead of the road.
"""

import os

EXCUSE = (
    "I got stuck behind a funeral procession for a goldfish "
    "and it felt rude to overtake."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it meets the gate, else raise."""
    line = line.strip()
    if not line:
        raise ValueError("excuse must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, max {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
