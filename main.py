"""Cat Crime Scene: Wordless Comedy entry.

Copies the pre-rendered wordless illustration (entry.png, beside this
script) to the output directory as entry.png.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate limit
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_path():
    """entry.png resolved relative to this script, not the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def validate(path):
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, outside 1..{MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    return size


def main():
    src = source_path()
    if not os.path.isfile(src):
        raise SystemExit(f"missing pre-rendered image: {src}")
    size = validate(src)
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    validate(dst)
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    sys.exit(main())
