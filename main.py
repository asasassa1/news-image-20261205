#!/usr/bin/env python3
"""Copy the finished poster to the output folder make.fun reads.

The image sums up the world news of Saturday 5 December 2026.
Only the Python standard library is used, and nothing here touches
the network, so two runs always produce identical bytes.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def png_size(data):
    """Return (width, height) from a PNG header, or None if not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()

    if not data:
        sys.exit("entry.png is empty")
    if len(data) > MAX_BYTES:
        sys.exit("entry.png is larger than 1 MiB")
    size = png_size(data)
    if size is None:
        sys.exit("entry.png is not a PNG")
    if size[0] <= 0 or size[1] <= 0:
        sys.exit("entry.png has no area")
    if size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        sys.exit("entry.png is larger than 1024x1024")
    if not data.endswith(b"IEND\xaeB`\x82"):
        sys.exit("entry.png does not end with an IEND chunk")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(data)} bytes, {size[0]}x{size[1]})")


if __name__ == "__main__":
    main()
