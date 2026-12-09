#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single original one-liner about laziness to /output/entry.txt.
No network access, no input files, no dependencies beyond the standard
library: the joke is a fixed string, and the program just delivers it.
The writing itself lives in write_entry(), so main() only decides
what to write and where it goes.
"""

import os

JOKE = (
    "I outsourced all my procrastination to future me — "
    "he's the hardest worker I know, he just never clocks in."
)

OUTPUT_PATH = "/output/entry.txt"


# Program ini sengaja dibuat sesederhana mungkin: satu string tetap,
# satu fungsi tulis, satu panggilan utama — tidak ada yang berubah
# di antara eksekusi, jadi outputnya selalu identik.
def write_entry(path, text):
    """Tulis teks ke path, buat direktori induknya bila belum ada."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, JOKE)


if __name__ == "__main__":
    main()
