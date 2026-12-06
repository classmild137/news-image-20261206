#!/usr/bin/env python3
"""news-image-20261206 entry: copy the rendered front page to /output.

The front page for Sunday 6 December 2026 is rendered in advance (see
render.py) and shipped beside this file as entry.png. This program only
copies that file to the grader's output directory, then self-checks the
competition's image gate (PNG, at most 1 MiB, at most 1024x1024) and
reports any problem on stderr.

Run outside the grader with MAKEFUN_OUTPUT_DIR standing in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The copy is byte-identical every run, so two runs write identical bytes.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    """Return (width, height) of a PNG from its IHDR chunk, else None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24:
        return None
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    faults = []
    if not os.path.isfile(src):
        print("missing shipped image: %s" % src, file=sys.stderr)
        return 1
    if os.path.getsize(src) > MAX_BYTES:
        faults.append("entry.png is %d bytes, over the %d cap"
                      % (os.path.getsize(src), MAX_BYTES))
    dims = png_dimensions(src)
    if dims is None:
        faults.append("entry.png is not a PNG I can measure")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        faults.append("entry.png is %dx%d, over the %d cap"
                      % (dims[0], dims[1], MAX_SIDE))
    if faults:
        for fault in faults:
            print("gate fault: " + fault, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes, %dx%d)" % (dst, os.path.getsize(dst),
                                          dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
