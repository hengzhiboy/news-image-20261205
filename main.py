#!/usr/bin/env python3
"""Deliver the finished 5 December front page.

The newspaper front page was rendered at build time and is stored in this
repository as entry.png. This script does no rendering of its own: it simply
places that finished image into the output directory, byte for byte.
"""

import os
from pathlib import Path

IMAGE_NAME = "entry.png"
CHUNK_SIZE = 65536


def main() -> int:
    repo_dir = Path(__file__).resolve().parent
    source = repo_dir / IMAGE_NAME
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE_NAME

    total = 0
    with source.open("rb") as reader, target.open("wb") as writer:
        while True:
            piece = reader.read(CHUNK_SIZE)
            if not piece:
                break
            writer.write(piece)
            total += len(piece)

    print(f"front page placed: {total} bytes written to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
