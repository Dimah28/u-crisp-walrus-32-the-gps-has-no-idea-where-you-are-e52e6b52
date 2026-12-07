#!/usr/bin/env python3
# Entry is a single fixed line; no network or randomness involved.
"""Write the GPS one-liner entry to entry.txt.

Deterministic, stdlib-only, no network. The output directory comes from
MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
import sys
from pathlib import Path

JOKE = (
    "In 100 metres, turn left. There is no road there, but I have never "
    "been wrong before, so I see no reason to start now."
)


def main() -> int:
    if not 1 <= len(JOKE) <= 200:
        print("error: entry must be 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not JOKE.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8", newline="")
    print(f"Wrote {len(JOKE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
