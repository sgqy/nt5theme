"""Writes the two kinds of icon fonts as WOFF2 files."""

import io
from dataclasses import dataclass

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.sbixGlyph import Glyph
from fontTools.ttLib.tables.sbixStrike import Strike
from PIL import Image

from .canvas import UNITS

EM = 1536
FIRST_CHARACTER = 0xE001


@dataclass(frozen=True)
class Picture:
    """The picture of a glyph at one size, and the place of its bottom left corner in pixels."""

    image: Image.Image
    x: int = 0
    y: int = 0

    def png(self):
        data = io.BytesIO()
        self.image.quantize(256).save(data, "PNG", optimize=True)
        return data.getvalue()


def outline(polygons):
    pen = TTGlyphPen(None)
    scale = EM / UNITS
    for polygon in polygons:
        points = [(round(x * scale), round(EM - y * scale)) for x, y in polygon]
        pen.moveTo(points[0])
        for point in points[1:]:
            pen.lineTo(point)
        pen.closePath()
    return pen.glyph()


def build(family, outlines):
    """A font in which each glyph is a square of one em that stands on the base line."""
    names = [".notdef", *(f"i{i}" for i in range(len(outlines)))]
    font = FontBuilder(EM, isTTF=True)
    font.setupGlyphOrder(names)
    font.setupCharacterMap({FIRST_CHARACTER + i: name for i, name in enumerate(names[1:])})
    font.setupGlyf(dict(zip(names, [outline([]), *outlines], strict=True)))
    # The left side bearing must be the left edge of the outline, or the outline moves.
    glyphs = font.font["glyf"]
    font.setupHorizontalMetrics({n: (EM, getattr(glyphs[n], "xMin", 0)) for n in names})
    font.setupHorizontalHeader(ascent=EM, descent=0)
    font.setupNameTable({"familyName": family, "styleName": "Regular"})
    font.setupOS2(
        sTypoAscender=EM, sTypoDescender=0, sTypoLineGap=0, usWinAscent=EM, usWinDescent=0
    )
    font.setupPost()
    # A fixed date (25 October 2001), so that the same drawings give the same file.
    font.updateHead(created=3086812800, modified=3086812800)
    font.font.recalcTimestamp = False
    font.font.flavor = "woff2"
    return font


def save_pictures(path, family, sizes, glyphs):
    """Save a font that holds pictures. A glyph is a list with one picture for each size."""
    square = outline([[(0, 0), (UNITS, 0), (UNITS, UNITS), (0, UNITS)]])
    glyphs = list(glyphs)
    font = build(family, [square] * len(glyphs))
    table = newTable("sbix")
    table.version, table.flags, table.strikes = 1, 1, {}
    for size, pictures in zip(sizes, zip(*glyphs, strict=True), strict=True):
        strike = Strike(ppem=size, resolution=72)
        strike.glyphs[".notdef"] = Glyph(glyphName=".notdef")
        for i, picture in enumerate(pictures):
            strike.glyphs[f"i{i}"] = Glyph(
                glyphName=f"i{i}",
                graphicType="png ",
                originOffsetX=picture.x,
                originOffsetY=picture.y,
                imageData=picture.png(),
            )
        table.strikes[size] = strike
    font.font["sbix"] = table
    font.font.save(path)


def save_outlines(path, family, shapes):
    """Save a font that holds each list of polygons as an outline."""
    build(family, [outline(polygons) for polygons in shapes]).font.save(path)
