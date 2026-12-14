#!/usr/bin/env python3
"""Loaf Achieved — make.fun entry.

Copies the embedded artwork (loaf.jpg, a 1024x1024 JPEG, about
214 KiB) to /output/entry.png, inside the gate: a whole PNG or JPEG,
at most 1 MiB and 1024 by 1024 pixels. Two runs are byte-identical
because the bytes come from the same file every time.

The picture: a tiny flour-dusted kitchen robot hoists a huge
lopsided sourdough loaf overhead on a wooden board, the loaf sagging
past the board's edge, one amber eye squinting with pride and the
other wide with worry, a flour handprint on its checkered apron, a
tipped flour sack beside it in a warm blurred kitchen. Charm first,
comedy second, clarity always: one focal point, readable at a
glance, no text and no watermark.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "loaf.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
