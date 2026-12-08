#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction for 2027 to /output/entry.txt.
Standard library only; no network, no input files.
"""

import os

LINE = (
    "By Q3 2027, OpenAI's autonomous agents will hold more Bitcoin "
    "than MicroStrategy, and Satoshi's wallet will move for the first "
    "time \u2014 to pay them."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
