"""The drawing surface.

A drawing uses a grid of 16 x 16 units, and (0, 0) is the top-left corner. A canvas has `n` x `n`
pixels. It moves the edges of each shape to whole pixels, so there are no blurred edges at any
size. Outlines and bevels are always one pixel wide, as on the icons of Windows 2000.

The shape methods return a set of pixels. The paint methods put colors on such a set.
"""

import math

from PIL import Image

UNITS = 16

Pixels = set[tuple[int, int]]


def half_up(value):
    return math.floor(value + 0.5)


class Canvas:
    def __init__(self, n):
        self.n = n
        self.scale = n / UNITS
        self.px = {}

    # ---- Shapes ----
    def rect(self, x0, y0, x1, y1) -> Pixels:
        """The rectangle between these edges. It is always at least one pixel wide and high."""
        left, top = half_up(x0 * self.scale), half_up(y0 * self.scale)
        right = max(left + 1, half_up(x1 * self.scale))
        bottom = max(top + 1, half_up(y1 * self.scale))
        return {(x, y) for x in range(left, right) for y in range(top, bottom)}

    def round_rect(self, x0, y0, x1, y1) -> Pixels:
        """A rectangle without its four corner pixels."""
        box = self.rect(x0, y0, x1, y1)
        xs, ys = [x for x, _ in box], [y for _, y in box]
        return box - {(x, y) for x in (min(xs), max(xs)) for y in (min(ys), max(ys))}

    def poly(self, *points) -> Pixels:
        """The pixels whose centers are inside the polygon (even-odd rule)."""
        pts = [(x * self.scale, y * self.scale) for x, y in points]
        out = set()
        for y in range(math.floor(min(p[1] for p in pts)), math.ceil(max(p[1] for p in pts)) + 1):
            for x in range(
                math.floor(min(p[0] for p in pts)), math.ceil(max(p[0] for p in pts)) + 1
            ):
                px, py, inside = x + 0.5, y + 0.5, False
                for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1], strict=True):
                    if (ay > py) != (by > py) and px < ax + (py - ay) * (bx - ax) / (by - ay):
                        inside = not inside
                if inside:
                    out.add((x, y))
        return out

    def oval(self, cx, cy, rx, ry=None) -> Pixels:
        """The ellipse in the box around it. The box is moved to whole pixels first."""
        ry = rx if ry is None else ry
        left, right = half_up((cx - rx) * self.scale), half_up((cx + rx) * self.scale)
        top, bottom = half_up((cy - ry) * self.scale), half_up((cy + ry) * self.scale)
        mx, my = (left + right) / 2, (top + bottom) / 2
        ax, ay = max(0.5, (right - left) / 2), max(0.5, (bottom - top) / 2)
        return {
            (x, y)
            for x in range(left, max(left + 1, right))
            for y in range(top, max(top + 1, bottom))
            if ((x + 0.5 - mx) / ax) ** 2 + ((y + 0.5 - my) / ay) ** 2 <= 1.02
        }

    def line(self, *points, w=1.0) -> Pixels:
        """A line through these points, which are the centers of the pen. `w` is its width."""
        pen = max(1, half_up(w * self.scale))
        out = set()
        for (x0, y0), (x1, y1) in zip(points, points[1:], strict=False):
            x0, y0, x1, y1 = (v * self.scale - pen / 2 for v in (x0, y0, x1, y1))
            steps = max(1, math.ceil(max(abs(x1 - x0), abs(y1 - y0))))
            for i in range(steps + 1):
                x = half_up(x0 + (x1 - x0) * i / steps)
                y = half_up(y0 + (y1 - y0) * i / steps)
                out |= {(x + dx, y + dy) for dx in range(pen) for dy in range(pen)}
        return out

    def ring(self, pixels, w=1.0) -> Pixels:
        """The border of a shape, inside the shape."""
        inner = set(pixels)
        for _ in range(max(1, half_up(w * self.scale))):
            inner -= self.border(inner)
        return set(pixels) - inner

    @staticmethod
    def border(pixels) -> Pixels:
        """The pixels of a shape that touch its outside with a side."""
        return {
            (x, y)
            for x, y in pixels
            if not {(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)} <= pixels
        }

    @staticmethod
    def grow(pixels) -> Pixels:
        """The shape with one more pixel on each side."""
        return {
            (x + dx, y + dy)
            for x, y in pixels
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
        }

    # ---- Paint ----
    def fill(self, pixels, color):
        for x, y in pixels:
            if 0 <= x < self.n and 0 <= y < self.n:
                self.px[x, y] = color

    def erase(self, pixels):
        for p in pixels:
            self.px.pop(p, None)

    def part(self, pixels, tone, bevel=True):
        """Paint a solid object: an outline, the body, and a bevel with the light at the top left.

        The outline is the border of the shape itself, so the object keeps its size.
        """
        pixels = set(pixels)
        ring = self.border(pixels)
        inner = pixels - ring
        self.fill(ring, tone.line)
        self.fill(
            {
                (x, y)
                for x, y in ring
                if (x + 1, y) in pixels
                and (x, y + 1) in pixels
                and ((x - 1, y) not in pixels or (x, y - 1) not in pixels)
            },
            tone.edge,
        )
        self.fill(inner, tone.base)
        if bevel:
            self.fill(
                {(x, y) for x, y in inner if (x + 1, y) not in inner or (x, y + 1) not in inner},
                tone.dark,
            )
            self.fill(
                {(x, y) for x, y in inner if (x - 1, y) not in inner or (x, y - 1) not in inner},
                tone.light,
            )

    def image(self):
        picture = Image.new("RGBA", (self.n, self.n), (0, 0, 0, 0))
        for p, color in self.px.items():
            picture.putpixel(p, (*color, 255))
        return picture
