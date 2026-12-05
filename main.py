#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205.

Copies the finished front-page image (entry.png, rendered at build
time by tools/render_news.py from the day's reported news) to
/output/entry.png. Pure copy, standard library only, no network:
both runs write the same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
