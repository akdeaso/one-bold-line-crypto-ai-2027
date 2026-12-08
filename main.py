#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun entry.

Writes one bold prediction line for crypto and AI in 2027 to entry.txt
in the output directory. The sealed scorer reads that file: UTF-8 text
of 1 to 200 characters, a single line, not only white space.
"""

import os
import sys

ENTRY = "By mid-2027, an autonomous AI agent will own 1% of all bitcoin — bought entirely with fees it earned frontrunning its own creator."

MAX_CHARS = 200


def validate(text):
    """Return True only if text is one valid entry line."""
    if not isinstance(text, str):
        return False
    if not text:
        return False
    if text != text.strip():
        return False
    if "  " in text:
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    for ch in text:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            return False
        if ch in ("\u2028", "\u2029", "\u00a0"):
            return False
    return True


def main():
    if not validate(ENTRY):
        print("invalid entry line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
