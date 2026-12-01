"""Build the wordmark from hscsa-blue.svg. Requires fonttools[woff] and rsvg-convert."""

import subprocess
from pathlib import Path
from xml.sax.saxutils import quoteattr

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

logos = Path(__file__).resolve().parent
font_path = logos.parents[1] / "static/fonts/dm-sans-latin.woff2"

with TTFont(font_path) as font:
    glyphs = font.getGlyphSet(location={"wght": 700})
    cmap = font.getBestCmap()
    outlines = SVGPathPen(glyphs)
    bounds = BoundsPen(glyphs)
    advance = 0
    for letter in "HSCSA":
        glyph = glyphs[cmap[ord(letter)]]
        translate = (1, 0, 0, 1, advance, 0)
        glyph.draw(TransformPen(outlines, translate))
        glyph.draw(TransformPen(bounds, translate))
        advance += glyph.width

left, bottom, right, top = bounds.bounds
scale = min(173 / (top - bottom), 713 / (right - left))
x = 480 - left * scale
y = 200 + (top + bottom) * scale / 2

symbol = (logos / "hscsa-blue.svg").read_text(encoding="utf-8")
symbol = symbol[symbol.index("<svg "):].strip()
symbol = symbol.replace("width='400pt' height='400pt'", 'width="400" height="400"', 1)

svg = logos / "hscsa-wordmark.svg"
svg.write_text(
    f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1217 400" width="1217" height="400" role="img" aria-labelledby="title">
  <title id="title">HSCSA</title>
  {symbol}
  <path fill="#10243a" transform="translate({x:.6f} {y:.6f}) scale({scale:.6f} {-scale:.6f})"
        d={quoteattr(outlines.getCommands())}/>
</svg>
''',
    encoding="utf-8",
)
subprocess.run(
    ["rsvg-convert", "--width", "2191", "--height", "720", "--output",
     str(logos / "hscsa-wordmark.png"), str(svg)],
    check=True,
)
