#!/usr/bin/env python3
"""Deliver the wordless hamster-and-croissant rescue picture.

The entry image ships beside this program as ``entry.png``. Running the
program validates that the picture is a real PNG within the gate limits
(at most 1 MiB) and copies it to ``/output/entry.png``, where the judge
reads it. Only the Python standard library is used, so the entry runs
anywhere Python 3 does.
"""

import os
import shutil
import struct
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
IMAGE_NAME = "entry.png"
SOURCE_PATH = os.path.join(ROOT, IMAGE_NAME)
DESTINATION_DIR = "/output"
DESTINATION_PATH = os.path.join(DESTINATION_DIR, IMAGE_NAME)
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Return (width, height) read from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def deliver(source=SOURCE_PATH, destination=DESTINATION_PATH):
    """Validate the bundled picture and copy it to the gate output."""
    if not os.path.isfile(source):
        raise FileNotFoundError(f"bundled image not found: {source}")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    width, height = png_dimensions(source)
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    return destination, size, width, height


def main(argv=None):
    try:
        destination, size, width, height = deliver()
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"wrote {destination}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
