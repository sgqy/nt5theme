# NT5 Classic icons

This Python package draws the icons of the extension. It writes them as fonts into `../themes`.

The fonts are already in the repository. You need this package only to change an icon.

## Commands

Install [uv](https://docs.astral.sh/uv/) first. Then run a command in this folder:

| Command | Result |
| --- | --- |
| `uv run build-icons` | Writes the fonts, the icon themes and the extension icon. |
| `uv run icon-sheet out.png` | Writes one picture that shows all icons. |

## Files

All files are in `src/nt5_assets`.

| File | Contents |
| --- | --- |
| `canvas.py` | The drawing surface. |
| `palette.py` | The colors. |
| `parts.py` | Objects that many icons use, for example a page. |
| `product_icons.py` | The color icons of the workbench. |
| `special_icons.py` | The scroll bar buttons, the dialog icons and the extension icon. |
| `glyphs.py` | The icons with one color, for example the arrows of a tree. They use the color of the text. |
| `file_icons.py` | The icons of files and folders. |
| `font.py` | Writes the fonts. |
| `build.py` | The command `build-icons`. |
| `sheet.py` | The command `icon-sheet`. |

## How to draw

Each icon is one drawing on a grid of 16 x 16 units. The canvas moves each shape to full pixels at each size. Thus one drawing gives a sharp picture at all sizes.
