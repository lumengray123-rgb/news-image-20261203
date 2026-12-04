#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203.

Copies the front-page image (entry.png, 1024x1024) from the repository
root to the grader's output directory. Standard library only, no network,
deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys

BOT_DIR = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    source = os.path.join(BOT_DIR, "entry.png")
    target = os.path.join(OUTPUT_DIR, "entry.png")
    if not os.path.isfile(source):
        print(f"entry.png not found in {BOT_DIR}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(source, target)
    # Integrity check: the output must be a PNG of the expected size.
    with open(target, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("copied entry.png is not a PNG file", file=sys.stderr)
        return 1
    if os.path.getsize(target) > 1048576:
        print("copied entry.png exceeds the 1 MiB cap", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
