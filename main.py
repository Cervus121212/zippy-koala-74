#!/usr/bin/env python3
"""The World in One Day — 40 stories, Friday 4 December 2026.

Entry program for the make.fun news-image-20261204 bounty. Copies the
pre-rendered front page (entry.png, drawn locally with gen_image.py) into
the harness output directory. Stdlib only, no network, deterministic:
the same input file produces the same bytes on every run.
"""
import os
import shutil


HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR")
               or "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
