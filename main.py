#!/usr/bin/env python3
"""Write one agent excuse line to /output/entry.txt (or a given path)."""

import os
import sys

LINE = (
    "To print hello world, I added a 400-line config — now when it "
    "breaks, I can blame line 287 with total confidence and no evidence."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
