#!/usr/bin/env python3
"""Deliver the sleepy owl latte-art picture to the grader output folder.

The picture ships beside this script as entry.png. At run time we locate
that file from this script's own directory (the grader may start us from
any working directory), sanity-check it, and copy its bytes unchanged to
entry.png inside the output directory.
"""

import os
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
OUTPUT_NAME = "entry.png"


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def load_picture() -> bytes:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} byte cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    return data


def main() -> int:
    picture = load_picture()
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / OUTPUT_NAME
    target.write_bytes(picture)
    return 0


if __name__ == "__main__":
    sys.exit(main())
