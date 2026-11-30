#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun entry.

Writes a single line, the funniest excuse for skipping a meeting,
to /output/entry.txt. Deterministic, Python 3.13 standard library
only, no network access, no randomness.
"""

import os

EXCUSE = (
    "I have to skip the meeting \u2014 my toddler has declared today a "
    "no-pants day and, as his manager, I have to attend."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only whitespace. This line is 112 characters, no trailing newline,
# so the file's byte length equals the line's character count.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
