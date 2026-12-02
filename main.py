#!/usr/bin/env python3
"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single fixed line to /output/entry.txt.
The output is a constant, so every run is byte-for-byte identical.
"""

import os

EXCUSE = "I got stuck behind a funeral procession \u2014 overtaking grief felt rude."

# The gate scorer requires 1 to 140 characters of non-whitespace UTF-8 text.
MIN_CHARS = 1
MAX_CHARS = 140

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS) or not text.strip():
        raise ValueError("excuse fails the 1-140 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
