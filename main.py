"""make.fun entry: One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold prediction line (<=200 characters) for crypto and AI in
2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import os
import sys

TEXT = (
    "By mid-2027, an autonomous AI agent will own 1% of all bitcoin \u2014 "
    "bought entirely with fees it earned frontrunning its own creator."
)

MAX_LEN = 200

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0xA0, 0x2028, 0x2029}


def validate(text):
    """Return an error string, or None when the text is a valid entry."""
    if not text or not text.strip():
        return "entry text is empty or whitespace only"
    if text != text.strip():
        return "entry text has leading or trailing whitespace"
    if len(text) > MAX_LEN:
        return "entry text is %d characters, over the %d limit" % (
            len(text),
            MAX_LEN,
        )
    if "\n" in text or "\r" in text:
        return "entry text must be a single line"
    bad = [c for c in text if ord(c) in _FORBIDDEN]
    if bad:
        return "entry text contains forbidden control characters: %r" % bad[:5]
    return None


def main():
    error = validate(TEXT)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    # Read the file back and re-validate it, so a write/encoding problem
    # can never silently hand the grader a different text than TEXT.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT + "\n":
        print("written file does not match entry text", file=sys.stderr)
        return 1
    error = validate(written.rstrip("\n"))
    if error is not None:
        print("written file invalid: %s" % error, file=sys.stderr)
        return 1
    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
