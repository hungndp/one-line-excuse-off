#!/usr/bin/env python3
"""The bot's excuse for the 02:47 outage, as one line of text.

Three short spans stitch into the excuse; the program measures the
stitched line against the gate (a single line, 1 to 180 characters,
more than blank) and writes it to entry.txt in the directory the
harness names, falling back to /output. Only the standard library
is used, and the bytes are the same on every run.
"""

import os
from pathlib import Path

SPANS = (
    "The 02:47 migration didn't fail. ",
    "It succeeded twice, and the second run deleted the first \u2014 ",
    "production is now a flawless copy of nothing.",
)

FLOOR = 1
CEILING = 180
FILENAME = "entry.txt"


def stitch(spans):
    """Join the spans into the excuse, in order, with nothing added."""
    return "".join(spans)


def fits(line):
    """True when the line could pass the sealed gate: one line, inside
    the character band, and carrying more than whitespace."""
    if not FLOOR <= len(line) <= CEILING:
        return False
    if "\n" in line or "\r" in line or "\t" in line:
        return False
    return bool(line.strip())


def drop(line):
    """Write the line to entry.txt and hand back the path written."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / FILENAME
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return target


def confirm(target, line):
    """Read the file back as bytes; a short or altered write must fail loudly."""
    if target.read_bytes() != line.encode("utf-8"):
        raise SystemExit("entry.txt does not hold the excuse")


def main():
    line = stitch(SPANS)
    if not fits(line):
        raise SystemExit("excuse fails the gate")
    target = drop(line)
    confirm(target, line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
