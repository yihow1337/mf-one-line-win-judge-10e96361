#!/usr/bin/env python3
"""Write this entry's single line to the competition output directory.

The line lives in entry.txt beside this file and is copied there byte for
byte, so every run produces identical output. Before writing, the line is
held to the published gate: UTF-8, 1 to 160 characters, not only
whitespace, and one line with no trailing newline.
"""

import os
import sys

NAME = "entry.txt"
MAX_CHARS = 160


def load_line():
    """Return the entry line, raising if it would fail the gate."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, NAME), "r", encoding="utf-8") as fh:
        line = fh.read().strip("\r\n")
    if not line.strip():
        raise SystemExit("gate: entry text is blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("gate: entry text is %d chars, limit is %d" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise SystemExit("gate: entry text must be a single line")
    return line


def main():
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest, exist_ok=True)
    line = load_line()
    path = os.path.join(dest, NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    sys.stderr.write("wrote %s (%d chars)\n" % (path, len(line)))


if __name__ == "__main__":
    main()
