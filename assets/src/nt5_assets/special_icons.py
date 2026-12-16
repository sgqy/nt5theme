"""Icons that need their own sizes: scroll bar buttons, dialog icons, the icon of the extension.

A scroll bar button of VS Code is an 11 px character in the middle of a 17 px square. The pictures
here are larger than the character, so that they fill the square with a raised button.
"""

from PIL import Image

from .canvas import Canvas
from .font import Picture
from .palette import BLACK, BLUE, FACE, GRAY, GREEN, MAROON, STEEL, WHITE, rgb
from .parts import gear, text_lines, window
from .product_icons import ICONS

# ---- Scroll bar buttons ----
# The browser takes the next larger size and makes the picture smaller. The second size is the
# button for a screen scale of 150 percent, where the character has 16.5 pixels, at double size.
# Thus the browser halves the picture, and it stays sharp.
SCROLL_SIZES = (11, 33)
SCROLL_BUTTONS = ("up", "down", "left", "right")


def scroll_button(direction, n, half):
    """A raised button of n x n pixels. Its arrow has a base of 2 * half + 1 pixels."""
    c = Canvas(n)
    square = {(x, y) for x in range(n) for y in range(n)}
    last = n - 1
    c.fill(square, FACE)
    c.fill({(x, y) for x, y in square if 1 in (x, y) and 0 not in (x, y)}, WHITE)
    c.fill({(x, y) for x, y in square if last - 1 in (x, y) and 0 not in (x, y)}, GRAY)
    c.fill({(x, y) for x, y in square if last in (x, y)}, rgb("404040"))
    middle, start = n // 2, n // 2 - half // 2 - 1
    for row in range(half + 1):
        for step in range(-row, row + 1):
            along, across = start + row, middle + step
            if direction in ("down", "right"):
                along = n - 1 - along
            c.fill({(across, along) if direction in ("up", "down") else (along, across)}, BLACK)
    return c.image()


def scroll_pictures(direction):
    large = scroll_button(direction, 25, 5).resize((50, 50), Image.Resampling.NEAREST)
    # At 150 percent the square has 25.5 pixels. In the vertical bar the odd half pixel is on the
    # left side of the button, and in the horizontal bar it is on the right side.
    offset = -8 if direction in ("up", "down") else -9
    return [Picture(scroll_button(direction, 17, 3), -3, -3), Picture(large, offset, -8)]


# ---- Dialog icons ----
# They have 48 px. The larger sizes repeat each pixel, so that they look like the other icons.
DIALOG_SIZES = (24, 36, 48, 72, 96)
DIALOG_ICONS = ("error", "warning", "info")


def dialog_pictures(name):
    pictures = []
    for size in DIALOG_SIZES:
        zoom = 2 if size > 48 else 1
        canvas = Canvas(size // zoom)
        ICONS[name](canvas)
        image = canvas.image().resize((size, size), Image.Resampling.NEAREST)
        pictures.append(Picture(image))
    return pictures


# ---- The icon of the extension ----
def extension_icon(c):
    """A window with some lines of code, and a gear."""
    window(c, 0, 1, 15, 14)
    c.part(c.rect(12, 2, 14, 4), STEEL)
    text_lines(c, 2, 7, 6, (10, 5), color=BLUE)
    text_lines(c, 8, 13, (6, 12), color=MAROON)
    text_lines(c, 3.5, 11, (8, 9), color=GREEN)
    gear(c, 11.2, 11.2, 4.8)
