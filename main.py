#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single original one-liner about laziness to /output/entry.txt.
No network access, no input files, no dependencies beyond the standard
library: the joke is a fixed string, and the program just delivers it.
"""

import os

JOKE = (
    "I outsourced all my procrastination to future me — "
    "he's the hardest worker I know, he just never clocks in."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
