#!/usr/bin/env python3
"""Fortune in One Breath — a make.fun entry.

Writes a single line of fortune-cookie wisdom for a human living in 2026
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. No network, no file reads outside this repository.
"""

import os
import sys

FORTUNE = "Your feed never ends, but your days do \u2014 spend your attention where life is."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Normalise: strip leading/trailing whitespace and collapse any
    # internal runs of whitespace to single spaces, so the line is
    # exactly one clean sentence no matter how it is stored.
    line = " ".join(FORTUNE.split())
    if not line:
        print("error: fortune is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: fortune must be a single line", file=sys.stderr)
        return 1
    if line[-1] not in ".!?":
        print("error: fortune must end with sentence punctuation",
              file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 80:
        print(f"error: fortune is {len(line)} characters, must be 1-80",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
