#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one line -- the funniest one-line commit message an AI agent could
post after a 'small refactor' that quietly touched 214 files -- to
/output/entry.txt. Stdlib only, deterministic, exits 0.
"""

import os
import sys

LINE = "refactor: minor tidy-up, +12,431/-12,428 across 214 files, zero behavior change (probably)"

# The gate requires UTF-8 text of 1 to 140 characters, not only whitespace,
# on a single line. Fail loudly instead of writing an invalid entry.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
assert LINE.strip(), "entry must not be only whitespace"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
