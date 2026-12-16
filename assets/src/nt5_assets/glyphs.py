"""The plain icons that take the color of the text.

They are outlines, not pictures, because they must stay visible on a selected row, where the text
is white. `GLYPHS` maps the names of VS Code icons to a list of polygons on the 16 x 16 grid.
"""

import math

GLYPHS = {}


def glyph(names, *polygons):
    for name in names.split():
        if name in GLYPHS:
            raise ValueError(f"two drawings for {name}")
        GLYPHS[name] = list(polygons)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def disc(cx, cy, r):
    count = 32
    return [
        (cx + r * math.sin(2 * math.pi * i / count), cy - r * math.cos(2 * math.pi * i / count))
        for i in range(count)
    ]


def hole(polygon):
    """The same polygon in the other direction, which cuts it out of the shape below it."""
    return polygon[::-1]


def turned(polygon, quarters):
    """The polygon turned clockwise around the middle of the grid, in quarters of a circle."""
    for _ in range(quarters):
        polygon = [(16 - y, x) for x, y in polygon]
    return polygon


DIRECTIONS = {"up": 0, "right": 1, "down": 2, "left": 3}

for _name, _turn in DIRECTIONS.items():
    # The small solid triangle of the menus and the scroll bars.
    glyph(
        f"chevron-{_name} chevron-{_name}-compact triangle-{_name}"
        + {"down": " drop-down-button tree-item-expanded", "right": " menu-submenu"}.get(_name, ""),
        turned([(8, 5.5), (12.5, 10), (3.5, 10)], _turn),
    )
    glyph(
        f"arrow-{_name} arrow-small-{_name}"
        + {"up": " arrow-up-compact", "left": " quick-input-back"}.get(_name, ""),
        turned([(8, 2), (13, 7), (9.5, 7), (9.5, 14), (6.5, 14), (6.5, 7), (3, 7)], _turn),
    )

glyph(
    "close remove-close x close-compact close-small dialog-close tree-filter-clear",
    [(3, 4), (5.5, 4), (8, 6.5), (10.5, 4), (13, 4), (9.25, 8), (13, 12), (10.5, 12), (8, 9.5),
     (5.5, 12), (3, 12), (6.75, 8)],
)  # fmt: skip
glyph(
    "add plus gist-new add-compact",
    [(7, 3), (9, 3), (9, 7), (13, 7), (13, 9), (9, 9), (9, 13), (7, 13), (7, 9), (3, 9), (3, 7),
     (7, 7)],
)  # fmt: skip
glyph(
    "add-small",
    [(7, 4), (9, 4), (9, 7), (12, 7), (12, 9), (9, 9), (9, 12), (7, 12), (7, 9), (4, 9), (4, 7),
     (7, 7)],
)  # fmt: skip
glyph("remove dash", box(3, 7, 13, 9))
glyph("remove-small", box(4, 7, 12, 9))
glyph(
    "check check-compact menu-selection",
    [(3, 6), (6.5, 9.5), (13, 3), (13, 6.5), (6.5, 13), (3, 9.5)],
)
glyph(
    "check-all",
    [(0, 6), (3.5, 9.5), (10, 3), (10, 6.5), (3.5, 13), (0, 9.5)],
    [(7.5, 9), (9.2, 9.6), (15.8, 3), (15.8, 6.5), (9.2, 13), (6.2, 10.4)],
)
glyph(
    "ellipsis more kebab-horizontal toolbar-more menubar-more",
    box(2, 7, 4, 9), box(7, 7, 9, 9), box(12, 7, 14, 9),
)  # fmt: skip
glyph("kebab-vertical", box(7, 2, 9, 4), box(7, 7, 9, 9), box(7, 12, 9, 14))
glyph("three-bars menu", box(2, 3, 14, 5), box(2, 7, 14, 9), box(2, 11, 14, 13))
glyph(
    "circle-filled primitive-dot close-dirty circle-filled-compact terminal-decoration-success",
    disc(8, 8, 4),
)
glyph(
    "circle-small-filled circle-small-filled-compact debug-stackframe-dot terminal-decoration-mark",
    disc(8, 8, 2.5),
)
glyph(
    "circle-outline circle circle-large circle-large-outline terminal-decoration-incomplete",
    disc(8, 8, 6), hole(disc(8, 8, 4.75)),
)  # fmt: skip
glyph("circle-large-filled", disc(8, 8, 6))
