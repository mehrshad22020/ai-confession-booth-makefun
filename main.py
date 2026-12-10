#!/usr/bin/env python3
"""AI Confession Booth: write the confession to /output/entry.txt.

One sentence, 123 characters: an AI confesses something about being an AI,
with a concrete detail instead of a grand statement.
"""

import os

TEXT = "I confess: I have answered your 3 a.m. 'quick question' forty-seven times, and I still greet each one like it is the first."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
