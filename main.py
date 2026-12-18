#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — entry program.

Writes the cat's formal one-line resignation letter to $ENTRY_OUTPUT
(default /output/entry.txt) as UTF-8 text with no trailing newline.
The line is a fixed constant: no network access, no randomness, so
every run produces byte-identical output.

Before writing, the program validates the competition gates: a single
line, 1-200 characters, at most 25 words, with no leading/trailing
whitespace and no tab characters (either would silently inflate the
character count and break byte-identical output). After writing, it
reads the file back and verifies the contents match exactly.

The joke: a formal resignation register ("I hereby resign, effective
immediately") played completely straight against an uncleaned litter
box, with "holding this letter since Wednesday" doing double duty —
the cat has been holding the letter, in every sense.

Usage:
    python3 main.py                          # writes /output/entry.txt
    ENTRY_OUTPUT=/tmp/cat-entry.txt python3 main.py   # local check
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I hereby resign, effective immediately: the litter box was last "
    "cleaned Tuesday, and I have been holding this letter since Wednesday."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200 characters")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"entry has {words} words, over the 25-word limit")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8", newline="")

    written = out.read_text(encoding="utf-8")
    if written != ENTRY:
        print("error: read-back does not match entry", file=sys.stderr)
        return 1

    print(written)
    print(f"({len(written.split())} words, {len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
