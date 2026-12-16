"""Writes the icon fonts, the two icon themes and the icon of the extension.

Usage: `uv run build-icons`
"""

import json
from pathlib import Path

from PIL import Image

from .canvas import Canvas
from .file_icons import FILE_ICONS, FILES
from .font import FIRST_CHARACTER, Picture, save_outlines, save_pictures
from .glyphs import GLYPHS
from .product_icons import ICONS
from .special_icons import (
    DIALOG_ICONS,
    DIALOG_SIZES,
    SCROLL_BUTTONS,
    SCROLL_SIZES,
    dialog_pictures,
    extension_icon,
    scroll_pictures,
)

ROOT = Path(__file__).resolve().parents[3]
THEMES = ROOT / "themes"

# Pixels per em of the pictures. VS Code shows most icons at 16 px, compact ones at 12 px, some at
# 14 px, and the activity bar at 24 px. Each size must be exact at a screen scale of 100, 125,
# 150 and 200 percent, because the browser blurs a picture that it must resize.
SIZES = (12, 14, 15, 16, 18, 20, 21, 24, 28, 30, 32, 36, 48)


def character(index):
    """The character of a glyph, in the CSS notation that VS Code expects."""
    return f"\\{FIRST_CHARACTER + index:X}"


def font_entry(font_id, size=None):
    entry = {
        "id": font_id,
        "src": [{"path": f"./{font_id}.woff2", "format": "woff2"}],
        "weight": "normal",
        "style": "normal",
    }
    return entry | ({"size": size} if size else {})


def numbered(table):
    """The different values of a table, and for each key the position of its value."""
    values = list(dict.fromkeys(table.values()))
    places = {value: i for i, value in enumerate(values)}
    return values, {key: places[value] for key, value in table.items()}


def pictures_of(draw):
    """The drawing at each of the normal sizes."""
    pictures = []
    for size in SIZES:
        canvas = Canvas(size)
        draw(canvas)
        pictures.append(Picture(canvas.image()))
    return pictures


def write_json(name, data):
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    (THEMES / name).write_text(text, encoding="utf-8", newline="\n")


def build_product_icons():
    both = set(ICONS) & set(GLYPHS)
    if both:
        raise ValueError(f"icons with two drawings: {sorted(both)}")
    definitions = {}

    def define(font_id, places):
        for name, i in places.items():
            definitions[name] = {"fontId": font_id, "fontCharacter": character(i)}

    drawings, places = numbered(ICONS)
    save_pictures(THEMES / "nt5-icons.woff2", "NT5 Icons", SIZES, map(pictures_of, drawings))
    define("nt5-icons", places)

    shapes, places = numbered({name: tuple(map(tuple, p)) for name, p in GLYPHS.items()})
    save_outlines(THEMES / "nt5-glyphs.woff2", "NT5 Glyphs", shapes)
    define("nt5-glyphs", places)

    save_pictures(
        THEMES / "nt5-dialogs.woff2",
        "NT5 Dialogs",
        DIALOG_SIZES,
        map(dialog_pictures, DIALOG_ICONS),
    )
    define("nt5-dialogs", {f"dialog-{name}": i for i, name in enumerate(DIALOG_ICONS)})

    save_pictures(
        THEMES / "nt5-scroll.woff2",
        "NT5 Scroll",
        SCROLL_SIZES,
        map(scroll_pictures, SCROLL_BUTTONS),
    )
    define("nt5-scroll", {f"scrollbar-button-{name}": i for i, name in enumerate(SCROLL_BUTTONS)})

    write_json(
        "nt5-classic-product-icon-theme.json",
        {
            "fonts": [
                font_entry(font_id)
                for font_id in ("nt5-icons", "nt5-glyphs", "nt5-dialogs", "nt5-scroll")
            ],
            "iconDefinitions": dict(sorted(definitions.items())),
        },
    )


def build_file_icons():
    drawings, places = numbered(FILE_ICONS)
    save_pictures(THEMES / "nt5-files.woff2", "NT5 Files", SIZES, map(pictures_of, drawings))
    theme = {
        "fonts": [font_entry("nt5-files", "16px")],
        "iconDefinitions": {name: {"fontCharacter": character(i)} for name, i in places.items()},
        "file": "file",
        "folder": "folder",
        "folderExpanded": "folder-open",
        "rootFolder": "root-folder",
        "rootFolderExpanded": "root-folder-open",
    }
    for key, field in (
        ("fileExtensions", "extensions"),
        ("fileNames", "names"),
        ("languageIds", "languages"),
    ):
        table = {}
        for icon, files in FILES.items():
            for item in getattr(files, field).split():
                if item in table:
                    raise ValueError(f"{key}: {item} has two icons: {table[item]} and {icon}")
                table[item] = icon
        theme[key] = dict(sorted(table.items()))
    write_json("nt5-classic-file-icon-theme.json", theme)


def build_extension_icon():
    canvas = Canvas(32)
    extension_icon(canvas)
    image = canvas.image().resize((256, 256), Image.Resampling.NEAREST)
    image.save(ROOT / "media" / "icon.png", optimize=True)


def main():
    build_product_icons()
    build_file_icons()
    build_extension_icon()
    for path in sorted(THEMES.iterdir()):
        print(f"{path.stat().st_size:>8}  {path.name}")
