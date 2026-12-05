#!/usr/bin/env python3
"""News-image entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file, drawn by draw.py from
the verified news of Saturday 5 December 2026. This program copies it to
/output/entry.png. The gate's limits are checked here so a local run shows
a refusal before submitting.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """A PNG's width and height from its IHDR, or None when it is no PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    size = picture_size(dst)
    nbytes = os.path.getsize(dst)
    problems = []
    if nbytes > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {nbytes} bytes "
                        f"(max {MAX_BYTES})")
    if size is None:
        problems.append("picture: entry.png is not a PNG whose size can "
                        "be read")
    else:
        w, h = size
        if w > MAX_WIDTH or h > MAX_HEIGHT:
            problems.append(f"picture cap: entry.png is {w}x{h} pixels "
                            f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
        elif w < 1 or h < 1:
            problems.append(f"picture cap: entry.png is {w}x{h} pixels "
                            "(min 1x1)")
    if problems:
        print(f"main.py: copied entry.png ({nbytes} bytes), but the gate "
              f"refuses it ({len(problems)} reason"
              f"{'s' if len(problems) != 1 else ''}):", file=sys.stderr)
        for line in problems:
            print(f"  {line}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({nbytes} bytes, {size[0]}x{size[1]} pixels)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
