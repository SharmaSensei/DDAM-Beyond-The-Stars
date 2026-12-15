"""Remove the notebook title line(s) at the top of a figure, so the LaTeX caption is the only label.

Usage: python tools/crop_titles.py figures/a1_1_ceiling.png 2
The number is how many text lines to remove from the top (title, or title + subtitle).
The original file is kept as <name>_titled.png the first time.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def text_bands(img, dark=215):
    rows = (np.asarray(img.convert("L")) < dark).any(axis=1)
    bands, start = [], None
    for i, r in enumerate(rows):
        if r and start is None:
            start = i
        if not r and start is not None:
            bands.append((start, i))
            start = None
    return bands


def crop_top(path, n_lines):
    path = Path(path)
    backup = path.with_name(path.stem + "_titled.png")
    src = backup if backup.exists() else path
    img = Image.open(src)
    if not backup.exists():
        img.save(backup)
    bands = text_bands(img)
    cut_after = bands[n_lines - 1][1]            # end of the last removed line
    next_start = bands[n_lines][0]               # first row of what we keep
    top = max(cut_after, next_start - 6)
    img.crop((0, top, img.width, img.height)).save(path)
    return top, img.height


if __name__ == "__main__":
    print(crop_top(sys.argv[1], int(sys.argv[2])))
