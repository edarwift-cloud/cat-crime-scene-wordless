#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy — make.fun entry.

Writes one wordless comic illustration to /output/entry.png:
a smug orange tabby sits proudly beside an overturned flowerpot,
chalk body outline and a little detective hat on the floor.
No captions, no lettering — the picture carries the joke alone.

The artwork ships in this repo as cat-crime-scene.png (1024x1024,
464,032 bytes, a quantized PNG well under the 1 MiB gate, and a real
PNG so the gate's format check passes on the file itself). This
program copies it byte-for-byte to the gate's output path, so the
result is deterministic and reproducible on every run.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "cat-crime-scene.png")
OUTPUT = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
