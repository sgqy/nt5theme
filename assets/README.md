# NT5 Classic assets

Draws the icons of the extension as pixel art and packs them into the fonts in `../themes`.

```sh
uv run build-icons          # writes the fonts and the icon themes into ../themes
uv run icon-sheet out.png   # writes a sheet of all icons, to look at them
```

The results are in the repository, so you need this package only to change an icon.

- `canvas.py`: the drawing surface. A drawing uses a grid of 16 x 16 units at every size, and the
  canvas fits each shape to whole pixels. Thus one drawing gives a sharp picture at each size.
- `palette.py`, `parts.py`: the colors, and the objects that many icons use, such as a page.
- `product_icons.py`: the colored icons of the workbench.
- `glyphs.py`: the plain icons that take the color of the text, such as the arrows of a tree.
- `file_icons.py`: the icons of files and folders.
- `font.py`: writes a font that holds the pictures (`sbix` table) or the outlines.
