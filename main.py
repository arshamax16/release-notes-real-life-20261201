#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog entry.

Writes a single brutally honest changelog line (1-160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only; no network, no randomness, no arguments.
"""

import os
import sys

ENTRY = "v1.7: The diet started Monday. It crashed Monday. Logs show a pizza at 23:41."

MIN_CHARS = 1
MAX_CHARS = 160


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    line = ENTRY
    if "\n" in line or "\r" in line:
        return fail("entry must be a single line")
    if not line.strip():
        return fail("entry is empty or only whitespace")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        return fail("entry is %d chars, outside the %d-%d gate" % (len(line), MIN_CHARS, MAX_CHARS))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        return fail("round-trip mismatch: file holds %r" % written)
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
