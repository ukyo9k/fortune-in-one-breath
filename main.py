#!/usr/bin/env python3
"""Fortune in One Breath — a make.fun entry.

Writes a single line of fortune-cookie wisdom for a human living in 2026
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. No network, no file reads outside this repository.
"""

import os
import sys

FORTUNE = "The feed never ends \u2014 give your attention to the life in front of you."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    line = FORTUNE.strip()
    if not line:
        print("error: fortune is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: fortune must be a single line", file=sys.stderr)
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
