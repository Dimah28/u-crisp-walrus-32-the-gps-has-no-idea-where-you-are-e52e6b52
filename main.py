#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes a single joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt.

Gate (from the bounty rules): the file must be UTF-8 text of 1 to 200
characters, not only whitespace, and a single line. The program is
deterministic and uses only the Python standard library.

The line, 118 characters — the calm nav voice, a confident wrong
turn, and a machine that refuses to doubt itself:
  In 100 metres, turn left. There is no road there, but I have never
  been wrong before, so I see no reason to start now.
"""

import os
import sys

ENTRY = (
    "In 100 metres, turn left. There is no road there, but I have "
    "never been wrong before, so I see no reason to start now."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text):
    """Check the entry against the bounty gate. Returns an error string or None.

    The gate is exact: 1-200 characters, not only whitespace, one line.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(text))
    if text.strip() == "":
        return "entry must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file's character count must equal the
    # entry's character count, so the gate sees exactly 118 characters.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
