"""The objects that many icons use. Positions are in units of the 16 x 16 grid."""

import math

from .canvas import half_up
from .palette import (
    BLACK,
    BLACK_TONE,
    BLUE_TONE,
    BROWN_TONE,
    DARK_STEEL,
    GRAY,
    GREEN_TONE,
    MANILA,
    NAVY,
    PAPER,
    RED_TONE,
    SCREEN_TONE,
    SKY_TONE,
    STEEL,
    WHITE,
    YELLOW,
    YELLOW_TONE,
    Tone,
)


# ---- Paper and folders ----
def page(c, x0=2, y0=1, x1=13, y1=15, fold=4, tone=PAPER):
    """A sheet of paper with a folded corner at the top right."""
    c.part(
        c.poly((x0, y0), (x1 - fold, y0), (x1, y0 + fold), (x1, y1), (x0, y1)), tone, bevel=False
    )
    corner = c.poly((x1 - fold, y0), (x1, y0 + fold), (x1 - fold, y0 + fold))
    c.fill(corner, tone.dark)
    c.fill(c.border(corner), tone.line)


def text_lines(c, x0, x1, *rows, color=GRAY):
    """Lines of text. A row is a position, or a position and the place where the line ends."""
    for row in rows:
        y, end = row if isinstance(row, tuple) else (row, x1)
        c.fill(c.rect(x0, y, end, y + 1), color)


def folder(c, x0=1, y0=3, x1=15, y1=14, tone=MANILA):
    """A closed folder."""
    tab = (x1 - x0) * 0.42
    c.part(
        c.poly(
            (x0, y0),
            (x0 + tab, y0),
            (x0 + tab + 2, y0 + 2),
            (x1, y0 + 2),
            (x1, y1),
            (x0, y1),
        ),
        tone,
    )
    c.fill(c.rect(x0 + 1, y0 + 3, x1 - 1, y0 + 4), tone.light)


def folder_open(c, x0=0, y0=3, x1=16, y1=14, tone=MANILA):
    """An open folder."""
    tab = (x1 - x0) * 0.35
    c.part(
        c.poly(
            (x0 + 1, y0),
            (x0 + 1 + tab, y0),
            (x0 + 3 + tab, y0 + 2),
            (x1 - 3, y0 + 2),
            (x1 - 3, y1),
            (x0 + 1, y1),
        ),
        tone,
    )
    c.part(
        c.poly((x0 + 3.4, y0 + 5), (x1, y0 + 5), (x1 - 3, y1), (x0 + 0.6, y1)),
        tone,
    )


# ---- Windows and devices ----
def window(c, x0=1, y0=2, x1=15, y1=14, body=WHITE, title=NAVY):
    """A window with a title bar."""
    c.part(c.rect(x0, y0, x1, y1), STEEL)
    c.fill(c.rect(x0 + 1, y0 + 1, x1 - 1, y0 + 3), title)
    c.fill(c.rect(x0 + 1, y0 + 4, x1 - 1, y1 - 1), body)


def monitor(c, x0=1, y0=1, x1=15, y1=14, screen=SCREEN_TONE):
    """A monitor with its foot."""
    middle = (x0 + x1) / 2
    c.part(c.rect(middle - 4, y1 - 2, middle + 4, y1), STEEL)
    c.part(c.round_rect(x0, y0, x1, y1 - 2), STEEL)
    c.part(c.rect(x0 + 2, y0 + 2, x1 - 2, y1 - 4), screen)


def drum(c, x0, y0, x1, y1, tone):
    """A drum, the sign of a database."""
    cx, rx = (x0 + x1) / 2, (x1 - x0) / 2
    body = c.oval(cx, y1 - 2, rx, 2) | c.rect(x0, y0 + 2, x1, y1 - 2) | c.oval(cx, y0 + 2, rx, 2)
    c.part(body, tone)
    lid = c.oval(cx, y0 + 2, rx, 2)
    c.fill(lid, tone.light)
    c.fill(c.border(lid), tone.line)


# ---- Tools ----
def lens(c, cx=6, cy=6, r=5, reach=4.5, glass=SKY_TONE):
    """A magnifier with its handle at the bottom right."""
    start, end = r * 0.75, r * 0.75 + reach
    handle = c.line((cx + start, cy + start), (cx + end, cy + end), w=2.6)
    c.part(handle, BROWN_TONE)
    rim = c.oval(cx, cy, r)
    c.fill(rim, BLACK)
    inner = rim - c.border(rim)
    c.fill(inner, DARK_STEEL.light)
    view = inner - c.border(inner) if c.n >= 20 else inner
    c.fill(view, glass.base)
    c.fill(c.line((cx - r * 0.45, cy + 0.2), (cx + 0.2, cy - r * 0.45), w=1) & view, WHITE)


def gear(c, cx=8, cy=8, r=7, tone=STEEL, teeth=8):
    """A gear wheel."""
    shape = c.oval(cx, cy, r * 0.74)
    for i in range(teeth):
        angle = 2 * math.pi * i / teeth
        ux, uy = math.cos(angle), math.sin(angle)
        half = r * 0.2
        shape |= c.poly(
            *(
                (cx + ux * d - uy * s, cy + uy * d + ux * s)
                for d, s in ((0, -half), (r, -half), (r, half), (0, half))
            )
        )
    hole = c.oval(cx, cy, r * 0.28)
    c.part(shape, tone)
    c.fill(c.grow(hole), tone.dark)
    c.fill(hole, BLACK)


def pencil(c, x0=2, y0=14, x1=13, y1=3, w=3.4, tone=YELLOW_TONE):
    """A pencil with its point at (x0, y0)."""
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length

    def band(start, end, half0, half1):
        return c.poly(
            *(
                (x0 + ux * d - uy * s, y0 + uy * d + ux * s)
                for d, s in ((start, -half0), (end, -half1), (end, half1), (start, half0))
            )
        )

    half = w / 2
    whole = band(0, 3.4, 0.4, half) | band(3.2, length, half, half)
    c.part(whole, tone)
    inner = whole - c.border(whole)
    c.fill(band(length - 2.4, length, half, half) & inner, RED_TONE.base)
    c.fill(band(0, 3.2, 0.4, half) & inner, MANILA.light)
    c.fill(band(0, 1.6, 0.4, half), BLACK)


def wrench(c, tone=STEEL):
    """A spanner from the bottom left to the top right."""
    shape = c.line((3, 13), (10, 6), w=3) | c.oval(11, 5, 4)
    shape -= c.poly((11, 5), (11.8, 0), (16, 0), (16, 4.2))
    c.part(shape, tone)


def disk(c, x0=1, y0=1, x1=15, y1=15):
    """A floppy disk."""
    c.part(c.poly((x0, y0), (x1, y0), (x1, y1), (x0 + 1, y1), (x0, y1 - 1)), BLUE_TONE)
    c.fill(c.rect(x0 + 3, y0 + 1, x1 - 3, y0 + 7), WHITE)
    text_lines(c, x0 + 4, x1 - 4, y0 + 2, y0 + 4)
    c.fill(c.rect(x0 + 3, y1 - 5, x1 - 3, y1 - 1), DARK_STEEL.light)
    c.fill(c.rect(x0 + 4, y1 - 4, x0 + 6, y1 - 1), NAVY)


# ---- People ----
def person(c, cx=8, top=1, r=3, bottom=15, half=6, shirt=BLUE_TONE):
    """The head and the shoulders of a person."""
    neck = top + 2 * r
    body = c.oval(cx, neck + 4, half, 4) | c.rect(cx - half, neck + 4, cx + half, bottom)
    c.part(body, shirt)
    c.part(c.oval(cx, top + r, r, r + 0.3), SKIN)
    hair = c.oval(cx, top + r, r, r + 0.3) & c.rect(cx - r, top - 1, cx + r, top + r * 0.8)
    c.fill(hair, BROWN_TONE.dark)


SKIN = Tone(
    base=(0xFC, 0xD0, 0xA0),
    light=(0xFF, 0xEC, 0xD4),
    dark=(0xE0, 0xA0, 0x68),
    edge=(0x98, 0x60, 0x30),
    line=(0x40, 0x20, 0x08),
)


# ---- Small signs for a corner ----
def sparkle(c, cx=12.5, cy=3.5, r=3.5):
    """The star that marks a new thing."""
    star = c.poly(
        *(
            (cx + (r if i % 2 == 0 else r * 0.32) * ux, cy + (r if i % 2 == 0 else r * 0.32) * uy)
            for i in range(8)
            for ux, uy in [(math.sin(math.pi * i / 4), -math.cos(math.pi * i / 4))]
        )
    )
    c.fill(c.grow(star), GOLD_LINE)
    c.fill(star, YELLOW)
    c.fill(c.oval(cx, cy, r * 0.3), WHITE)


GOLD_LINE = (0xA0, 0x68, 0x00)


def sign(c, kind, x0=9, y0=9, size=7):
    """A small sign in a corner: add, remove, cross, check, change, play or stop."""
    x1, y1 = x0 + size, y0 + size
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    arm = size * 0.26
    if kind == "play":
        c.part(c.poly((x0 + 0.5, y0), (x1, cy), (x0 + 0.5, y1)), GREEN_TONE)
        return
    if kind == "stop":
        c.part(c.rect(x0 + 1, y0 + 1, x1, y1), RED_TONE)
        return
    tones = {"add": GREEN_TONE, "check": GREEN_TONE, "remove": RED_TONE, "cross": RED_TONE}
    ball = c.oval(cx, cy, size / 2)
    c.part(ball, tones.get(kind, BLUE_TONE), bevel=False)
    mark = set()
    if kind in ("add", "remove"):
        mark |= c.line((cx - arm, cy), (cx + arm, cy), w=1.2)
    if kind == "add":
        mark |= c.line((cx, cy - arm), (cx, cy + arm), w=1.2)
    if kind == "cross":
        mark |= c.line((cx - arm, cy - arm), (cx + arm, cy + arm), w=1.2)
        mark |= c.line((cx - arm, cy + arm), (cx + arm, cy - arm), w=1.2)
    if kind == "check":
        mark |= c.line((cx - arm, cy), (cx - arm / 3, cy + arm), (cx + arm, cy - arm), w=1.2)
    if kind == "change":
        mark |= c.oval(cx, cy, size * 0.2)
    c.fill(mark, WHITE)


# ---- Arrows ----
def arrow(c, x0, y0, x1, y1, tone=BLUE_TONE, shaft=3.0, head=4.0, half=4.0):
    """A solid arrow with its point at (x1, y1)."""
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    neck = length - head
    c.part(
        c.poly(
            *(
                (x0 + ux * d - uy * s, y0 + uy * d + ux * s)
                for d, s in (
                    (0, -shaft / 2),
                    (neck, -shaft / 2),
                    (neck, -half),
                    (length, 0),
                    (neck, half),
                    (neck, shaft / 2),
                    (0, shaft / 2),
                )
            )
        ),
        tone,
    )


def arc_arrow(c, start, end, cx=8, cy=8, r=5, tone=GREEN_TONE, w=2.6, head=3.2):
    """A round arrow. Angles are in degrees, 0 points up, and they grow clockwise."""

    def at(angle, radius):
        a = math.radians(angle)
        return cx + radius * math.sin(a), cy - radius * math.cos(a)

    way = 1 if end > start else -1
    span = math.degrees(head / r) * way
    stop = end - span
    count = 14
    angles = [start + (stop - start) * i / count for i in range(count + 1)]
    outer = [at(a, r + w / 2) for a in angles]
    inner = [at(a, r - w / 2) for a in reversed(angles)]
    body = c.poly(*outer, *inner)
    point = c.poly(at(stop, r + head), at(end + span * 0.15, r), at(stop, r - head))
    c.part(body | point, tone)


def play(c, x0=3, y0=2, x1=13, y1=14, tone=GREEN_TONE):
    c.part(c.poly((x0, y0), (x1, (y0 + y1) / 2), (x0, y1)), tone)


def bug(c, cx=8, cy=8.5, rx=4, ry=5, tone=RED_TONE):
    """A beetle with six legs."""
    for dy, out in ((-ry * 0.5, -1.6), (0.2, 0), (ry * 0.55, 1.8)):
        for side in (-1, 1):
            c.fill(
                c.line(
                    (cx + side * rx * 0.6, cy + dy),
                    (cx + side * (rx + 1.4), cy + dy),
                    (cx + side * (rx + 2.6), cy + dy + out),
                    w=0.9,
                ),
                BLACK,
            )
    c.part(c.oval(cx, cy - ry * 0.75, rx * 0.65, ry * 0.45), BLACK_TONE)
    c.part(c.oval(cx, cy + ry * 0.12, rx, ry * 0.88), tone)
    c.fill(c.line((cx, cy - ry * 0.5), (cx, cy + ry * 0.85), w=0.8), BLACK)
    for sx, sy in ((-0.5, -0.1), (0.5, -0.1), (-0.45, 0.5), (0.45, 0.5)):
        c.fill(c.oval(cx + sx * rx, cy + sy * ry, 0.75), BLACK)


def ball(c, cx, cy, r, tone):
    """A shaded ball."""
    shape = c.oval(cx, cy, r)
    c.part(shape, tone, bevel=False)
    inner = shape - c.border(shape)
    c.fill(inner - c.oval(cx - r * 0.2, cy - r * 0.2, r * 0.85), tone.dark)
    c.fill(c.oval(cx - r * 0.3, cy - r * 0.3, max(0.5, r * 0.28)) & inner, tone.light)


def bubble(c, x0=1, y0=2, x1=15, y1=11, tone=YELLOW_TONE, tail=3.5, left=True):
    """A speech bubble."""
    start = x0 + 3 if left else x1 - 3
    way = 1 if left else -1
    c.part(
        c.round_rect(x0, y0, x1, y1)
        | c.poly((start, y1 - 1.5), (start + way * 4, y1 - 1.5), (start - way * 0.4, y1 + tail)),
        tone,
        bevel=False,
    )


# ---- Small text. The strokes are always a whole number of pixels wide. ----
def letters(c, rows, cx, cy, color, fit=None):
    """Draw a pattern of characters around a center: each `#` is one square of the pen.

    The pen is one unit wide, or narrower if the pattern must fit into `fit` units.
    """
    columns = max(len(row) for row in rows)
    pen = max(1, int(fit * c.scale / columns)) if fit else max(1, half_up(c.scale))
    x0 = half_up(cx * c.scale - columns * pen / 2)
    y0 = half_up(cy * c.scale - len(rows) * pen / 2)
    c.fill(
        {
            (x0 + i * pen + dx, y0 + j * pen + dy)
            for j, row in enumerate(rows)
            for i, mark in enumerate(row)
            if mark != " "
            for dx in range(pen)
            for dy in range(pen)
        },
        color,
    )
    return pen


# Each character is 5 squares high and at most 4 wide.
FONT = {
    "A": " # |# #|###|# #|# #", "B": "## |# #|## |# #|## ", "C": " ##|#  |#  |#  | ##",
    "D": "## |# #|# #|# #|## ", "E": "###|#  |## |#  |###", "F": "###|#  |## |#  |#  ",
    "G": " ##|#  |# #|# #| ##", "H": "# #|# #|###|# #|# #", "I": "###| # | # | # |###",
    "J": "  #|  #|  #|# #| # ", "K": "# #|# #|## |# #|# #", "L": "#  |#  |#  |#  |###",
    "M": "# #|###|###|# #|# #", "N": "#  #|## #|# ##|#  #|#  #", "O": " # |# #|# #|# #| # ",
    "P": "## |# #|## |#  |#  ", "Q": " # |# #|# #|## | ##", "R": "## |# #|## |# #|# #",
    "S": " ##|#  | # |  #|## ", "T": "###| # | # | # | # ", "U": "# #|# #|# #|# #|###",
    "V": "# #|# #|# #|# #| # ", "W": "# #|# #|###|###|# #", "X": "# #|# #| # |# #|# #",
    "Y": "# #|# #| # | # | # ", "Z": "###|  #| # |#  |###", "0": "###|# #|# #|# #|###",
    "1": " # |## | # | # |###", "2": "## |  #| # |#  |###", "3": "## |  #| # |  #|## ",
    "7": "###|  #| # | # | # ", "+": "   | # |###| # |   ", "#": "# #|###|# #|###|# #",
    "{": " ##| # |#  | # | ##", "}": "## | # |  #| # |## ", "<": "  #| # |#  | # |  #",
    ">": "#  | # |  #| # |#  ", "/": "  #|  #| # |#  |#  ", "*": "   |# #| # |# #|   ",
    "-": "   |   |###|   |   ", "$": " ##|## | # | ##|## ", "!": "#|#|#| |#", ".": " | | | |#",
}  # fmt: skip


def word(text):
    """The pattern of a short text, for `letters`."""
    shapes = [FONT[character].split("|") for character in text]
    return [" ".join(shape[row] for shape in shapes) for row in range(5)]
