#!/usr/bin/env python3
"""Duskline Funny Line — writes one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Writes only to $MAKEFUN_OUTPUT_DIR, never to the repo directory.
If the output directory cannot be written, exit 0 in a controlled way.
"""

import os
import sys

LINE = "The sunset and I have the same problem: we peak for ten minutes and then disappear without explanation."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
