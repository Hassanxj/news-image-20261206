#!/usr/bin/env python3
"""Copy the WORLD NEWS front-page image to the output directory.

The entry image (entry.png) sits next to this script. This program copies
it byte-for-byte to /output/entry.png, or to the directory named by the
MAKEFUN_OUTPUT_DIR environment variable when that variable is set.
Standard library only: no third-party modules, no network access.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(source):
        sys.stderr.write("entry.png not found next to main.py\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
