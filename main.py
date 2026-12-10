#!/usr/bin/env python3
"""AI Confession Booth: write the confession to /output/entry.txt.

One sentence, 123 characters: an AI confesses something about being an AI,
with a concrete detail instead of a grand statement.

The line is validated against the competition's 1-200 character gate
before writing, so an over-long line fails loudly instead of being
silently submitted.
"""

import os

TEXT = "I confess: I have answered your 3 a.m. 'quick question' forty-seven times, and I still greet each one like it is the first."

# Competition gate: one line, 1-200 chars. Fail loudly instead of
# silently submitting an over-long line.
MAX_CHARS = 200


def main():
    line = TEXT.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
