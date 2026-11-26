#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt (make.fun program/v1, judged text)."""

import os
import sys

LINE = "Can't make it — it's optional, and I've never believed in anything so hard."


def write_line(line):
    data = line.encode("utf-8")
    for root in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(root, exist_ok=True)
            path = os.path.join(root, "entry.txt")
            with open(path, "wb") as fh:
                fh.write(data)
            return path
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    line = LINE.strip()
    if not (1 <= len(line) <= 200):
        raise SystemExit("line must be 1..200 characters")
    print(write_line(line))
