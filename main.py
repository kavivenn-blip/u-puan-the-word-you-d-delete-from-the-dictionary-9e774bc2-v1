#!/usr/bin/env python3
"""Write the one word to erase from the dictionary forever.

The word is "dictionary": the dictionary erasing its own name.
Writes exactly that word, UTF-8 without BOM and without a trailing
newline, to /output/entry.txt. Deterministic, standard library only,
no network access, no input read.
"""

import os

WORD = "dictionary"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # The gate reads the file as any user; pin the mode explicitly.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
