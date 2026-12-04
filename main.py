"""Deliver the 3 December 2026 front page for the make.fun news-image entry.

The artwork itself is baked into this repository as entry.png; this module
only checks that picture and places an identical copy where the grader
expects it.
"""

from __future__ import annotations

import os
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1_048_576
MAX_SIDE_PIXELS = 1024
PICTURE_NAME = "entry.png"
DEFAULT_OUTPUT = "/output"


def _picture_beside_this_file() -> Path:
    """Where the artwork lives: in the same folder as this program."""
    return Path(__file__).resolve().parent / PICTURE_NAME


def _destination() -> Path:
    """Where the copy goes: MAKEFUN_OUTPUT_DIR, or /output when unset."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT
    return Path(chosen) / PICTURE_NAME


def _inspect_picture(path: Path) -> bytes:
    """Read the picture and reject anything that is not a small PNG."""
    blob = path.read_bytes()
    if len(blob) > MAX_IMAGE_BYTES:
        raise SystemExit(
            f"entry image is {len(blob)} bytes, over the "
            f"{MAX_IMAGE_BYTES}-byte cap"
        )
    if not blob.startswith(PNG_SIGNATURE):
        raise SystemExit("entry image does not start with the PNG signature")
    _check_dimensions(blob)
    return blob


def _check_dimensions(blob: bytes) -> None:
    """Reject a picture wider or taller than the 1024-pixel cap.

    The width and height live in the IHDR chunk as big-endian words at
    offsets 16 and 20 of the file.
    """
    if len(blob) < 24:
        raise SystemExit("entry image is too short to hold a PNG header")
    width, height = struct.unpack(">II", blob[16:24])
    if width > MAX_SIDE_PIXELS or height > MAX_SIDE_PIXELS:
        raise SystemExit(
            f"entry image is {width}x{height}, over the "
            f"{MAX_SIDE_PIXELS}-pixel side cap"
        )


def main() -> int:
    source = _picture_beside_this_file()
    if not source.is_file():
        raise SystemExit(f"no entry image beside this program: {source}")
    blob = _inspect_picture(source)
    target = _destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(blob)
    print(f"wrote {len(blob)} bytes to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
