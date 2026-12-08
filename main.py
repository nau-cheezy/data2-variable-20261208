#!/usr/bin/env python3
"""Why Every Variable Is Now Data2 — print the one-line entry.

The entry is a single sentence: a variable is data2 because it carries its
value, its history and its intent; the name is only the label on the data.
The program reads the entry from entry.txt next to it, so the printed line
is always exactly the submitted line.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def main() -> None:
    print(ENTRY_FILE.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
