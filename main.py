#!/usr/bin/env python3
"""One Word Monday — make.fun bounty entry.

Writes exactly one word summing up Monday to /output/entry.txt.

Word choice (pass 2, revised): "unmuted" — the weekend was quiet, Monday
turns the volume back on: alarms, notifications, traffic, meetings.
Revised from pass 1's "unpaused": same play on a paused weekend, but the
sound metaphor lands the Monday feeling at once instead of asking the reader
to work out a pause/play image first (judge criterion 2 outranks freshness).
Gate: UTF-8 text, 1-16 characters, a single word, no whitespace.
"""

import os
import sys

WORD = "unmuted"


def _output_path() -> str:
    # The grader names its output folder MAKEFUN_OUTPUT_DIR; honour it
    # first, then the kit's OUTPUT_PATH, then the /output default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    output_path = _output_path()
    text = WORD

    # Self-check against the kit gate before writing.
    if not (1 <= len(text) <= 16):
        print(f"gate fail: length {len(text)} not in 1..16", file=sys.stderr)
        return 1
    if not text.strip() or any(ch.isspace() for ch in text):
        print("gate fail: entry must be a single word, no whitespace", file=sys.stderr)
        return 1

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the word, no trailing newline: the artifact is the word.
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {output_path}: {text!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
