#!/usr/bin/env python3
"""Dec 6 world news in one image: copy entry.png to the output dir.

Verifies the PNG magic bytes and the 1 MiB size cap before and after
copying, so a corrupt or oversized image fails loudly instead of
submitting silently.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB cap for the entry image
WIDTH, HEIGHT = 1024, 1024  # the front page is rendered at this size


def read_png_size(path):
    """Return (width, height) from the PNG IHDR chunk."""
    with open(path, "rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        magic = f.read(8)
    if magic != PNG_MAGIC:
        print(f"error: {src} is not a PNG file", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"error: entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    dims = read_png_size(src)
    if dims != (WIDTH, HEIGHT):
        print(f"error: entry.png is {dims}, expected {(WIDTH, HEIGHT)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        print("error: copied entry.png size differs from source", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
