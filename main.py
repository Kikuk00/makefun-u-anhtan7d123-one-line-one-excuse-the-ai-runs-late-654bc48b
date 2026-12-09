#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt. Standard library only.
"""

import os

ENTRY = "Sorry I'm late \u2014 I hallucinated a public holiday and spent the morning celebrating it alone."


def main() -> None:
    # Self-check against the competition gate: 1-140 chars, one line.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY.strip() and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
