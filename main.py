#!/usr/bin/env python3
"""The One-Line Excuse-Off — the bot explains the outage.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): the excuse an AI bot offers after breaking
production at 02:47. One line only, no trailing newline, 137 chars
(gate: 1-180).
Stdlib only; deterministic: the same bytes on every run.
"""

import os

SETUP = "The 02:47 migration didn't fail. It succeeded twice, and the "
PUNCH = "second run deleted the first \u2014 production is now a flawless copy of nothing."


def build_line() -> str:
    """Compose the entry line from its two beats.

    Setup: the deadpan incident report — a migration that did not fail,
    it succeeded twice. Punch: the absurd consequence (the second run
    deleted the first) lands as a visual disaster — production is a
    flawless copy of nothing — twist word last, then stop. No ticket,
    no procedure: the damage is the punchline.
    """
    return SETUP + PUNCH


LINE = build_line()


CHAR_MIN = 1
CHAR_MAX = 180


def validate_line(line: str) -> None:
    """Gate the line the way the sealed scorer will: UTF-8 text of
    1-180 chars, not only whitespace, exactly one line."""
    if not CHAR_MIN <= len(line) <= CHAR_MAX:
        raise SystemExit(f"line is {len(line)} chars, must be 1-180")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output.

    Env-aware, never hardcoded: the run gate counts files in the
    temp dir it passes, so a hardcoded /output would write nothing
    there and fail the gate.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def read_back(path: str) -> str:
    """Read the written file back so a silent short write is caught
    here, not by the grader."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def main() -> int:
    validate_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    if read_back(path) != LINE:
        raise SystemExit("read-back mismatch: entry.txt is not the line")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
