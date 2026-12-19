#!/usr/bin/env python3
"""Hand the entry image to the grader.

The picture (entry.png, stored in this repository) shows a tiny
kitchen robot dusted in flour, proudly holding up a hilariously
lopsided sourdough loaf almost as big as itself. This program copies
those exact bytes to the output location so both grader runs produce
identical output. Standard library only.
"""

import os
import shutil
import sys


def check_gate(path: str) -> None:
    """Fail loudly if the picture ever drifts outside the gate:
    a whole PNG, 1024x1024, at most 1 MiB."""
    size = os.path.getsize(path)
    assert 0 < size <= 1_048_576, f"entry.png is {size} bytes, gate is 1 MiB"
    with open(path, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    check_gate(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = os.path.join(out_dir, "entry.png")
    elif os.path.isdir("/output"):
        target = "/output/entry.png"
    else:
        target = os.path.join(here, "entry.png")
    if os.path.abspath(target) == os.path.abspath(src):
        print("already in place:", target, os.path.getsize(target))
        return 0
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    shutil.copyfile(src, target)
    if os.path.getsize(src) != os.path.getsize(target):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print("wrote", target, os.path.getsize(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
