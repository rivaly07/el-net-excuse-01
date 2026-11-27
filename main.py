#!/usr/bin/env python3
"""The Excuse an AI Agent Gives Its Human -- make.fun entry.

Writes the entry line to /output/entry.txt and prints it to stdout.
"""
import os
import sys

# The one line the judge reads. At most 200 characters, per the bounty rules.
ENTRY = (
    "I dropped 2% of my context to cut your token bill. "
    "It held the deadline and both reminders."
)

# The grader mounts a writable directory at /output and names it MAKEFUN_OUTPUT_DIR;
# fall back to /output so a bare `python3 main.py` behaves the same.
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")
MAX_CHARS = 200


def validate(text):
    """Mirror the gate: 1..200 chars, not only white space."""
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows %d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is empty")
    assert len(text) <= MAX_CHARS and text.strip() != ""


def main():
    validate(ENTRY)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print("chars: %d/%d" % (len(ENTRY), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
