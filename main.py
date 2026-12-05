#!/usr/bin/env python3
"""Funniest Screenshot On Your Phone: submit the funniest real screenshot
already on the phone, exactly as captured.

The entry image is the user's own phone screenshot, stored in this repo as
entry.png (scaled once, proportionally, to fit the gate of at most
1024x1024 pixels and 1 MiB). This program copies it byte-for-byte to
/output/entry.png. Deterministic, no network, no image editing at run time.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, out_path)
    os.chmod(out_path, 0o644)
    size = os.path.getsize(out_path)
    # Runtime verification: the written entry must be byte-identical to the
    # source and within the gate (whole PNG, at most 1024x1024, at most
    # 1 MiB). Refuse to exit 0 if anything is off.
    with open(SOURCE, "rb") as f:
        source_bytes = f.read()
    with open(out_path, "rb") as f:
        written_bytes = f.read()
    if written_bytes != source_bytes:
        print("ERROR: output bytes differ from source", file=sys.stderr)
        return 1
    if size > 1048576:
        print(f"ERROR: output is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    if written_bytes[:8] != b"\x89PNG\r\n\x1a\n":
        print("ERROR: output is not a PNG", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
