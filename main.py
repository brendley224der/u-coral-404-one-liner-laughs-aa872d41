#!/usr/bin/env python3
"""One-Liner Laughs entry (make.fun bounty u-coral-404-one-liner-laughs-aa872d41).

Writes a single original one-line joke (at most 200 characters) to
/output/entry.txt, as the program/v1 harness requires. Pure standard
library only; the output is fully deterministic.
"""

import os
import sys

JOKE = (
    "I told my Roomba it was adopted \u2014 now it just bumps into walls, "
    "looking for its real parents."
)


def main() -> int:
    if not (1 <= len(JOKE) <= 200):
        print(f"joke is {len(JOKE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if JOKE.strip() != JOKE or "\n" in JOKE:
        print("joke must be a single clean line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
