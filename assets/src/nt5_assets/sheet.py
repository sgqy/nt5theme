"""Writes a sheet of all icons, to look at them.

Usage: `uv run icon-sheet out.png [size] [zoom] [first letters of names ...]`
"""

import math
import sys

from PIL import Image, ImageDraw

from .canvas import Canvas
from .file_icons import FILE_ICONS
from .palette import BLACK
from .product_icons import ICONS


def unique_drawings():
    """Each drawing once, under its first name."""
    seen = {}
    for prefix, table in (("", ICONS), ("f/", FILE_ICONS)):
        for name, draw in table.items():
            seen.setdefault(draw, prefix + name)
    return {name: draw for draw, name in seen.items()}


def sheet(size, zoom, names):
    drawings = unique_drawings()
    if names:
        drawings = {n: d for n, d in drawings.items() if any(n.startswith(p) for p in names)}
    cell_w, cell_h = max(size * zoom + 8, 84), size * zoom + 18
    columns = max(1, 1500 // cell_w)
    rows = math.ceil(len(drawings) / columns)
    out = Image.new("RGB", (columns * cell_w, rows * cell_h), "#d4d0c8")
    pen = ImageDraw.Draw(out)
    for i, (name, draw) in enumerate(drawings.items()):
        canvas = Canvas(size)
        draw(canvas)
        big = canvas.image().resize((size * zoom, size * zoom), Image.Resampling.NEAREST)
        x, y = (i % columns) * cell_w, (i // columns) * cell_h
        out.paste(big, (x + 4, y + 2), big)
        pen.text((x + 2, y + size * zoom + 4), name[:15], fill=BLACK)
    return out


def main():
    path, *rest = sys.argv[1:]
    size = int(rest[0]) if rest else 24
    zoom = int(rest[1]) if len(rest) > 1 else 2
    sheet(size, zoom, rest[2:]).save(path)
