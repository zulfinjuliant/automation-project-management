"""SVG drawing for the README graphics. Text becomes glyph outlines, so no font has to be installed."""
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT = Path(__file__).resolve().parents[1] / "assets" / "fonts" / "jost" / "latin.woff2"

# Blue field and ink carry the pictures; amber only marks what a person has to watch or decide.
BLUE, INK, WHITE, PALE, SOFT, AMBER = "#0A4BD6", "#06143F", "#FFFFFF", "#9DBBFF", "#DCE6FF", "#FFB81C"


@lru_cache(maxsize=None)
def face(weight):
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    return font, font.getBestCmap(), font.getGlyphSet()


class Canvas:
    def __init__(self, width, height, background, title):
        self.width, self.height, self.title = width, height, title
        self.glyphs, self.body = {}, []
        self.rect(0, 0, width, height, background)

    def measure(self, text, size, weight=400):
        font, cmap, _ = face(weight)
        missing = "".join(sorted({c for c in text if ord(c) not in cmap}))
        if missing:
            raise ValueError(f"the font has no glyph for {missing!r} in: {text}")
        return sum(font["hmtx"][cmap[ord(c)]][0] for c in text) * size / font["head"].unitsPerEm

    def wrap(self, text, size, width, weight=400):
        lines = [""]
        for word in text.split():
            joined = f"{lines[-1]} {word}".strip()
            if lines[-1] and self.measure(joined, size, weight) > width:
                lines.append(word)
            else:
                lines[-1] = joined
        return lines

    def text(self, x, y, text, size, fill, weight=400, anchor="start", halo=""):
        font, cmap, glyphs = face(weight)
        length = self.measure(text, size, weight)
        if anchor != "start":
            x -= length * (1 if anchor == "end" else 0.5)
        if x < 0 or x + length > self.width:
            raise ValueError(f"text runs off the picture '{self.title}': {text}")
        uses, pen_x = [], 0
        for char in text:
            name = cmap[ord(char)]
            if char != " ":
                key = f"w{weight}-{ord(char)}"
                if key not in self.glyphs:
                    pen = SVGPathPen(glyphs)
                    glyphs[name].draw(pen)
                    self.glyphs[key] = pen.getCommands()
                uses.append(f'<use href="#{key}" x="{pen_x}"/>')
            pen_x += font["hmtx"][name][0]
        scale = size / font["head"].unitsPerEm
        place = f'transform="translate({x:.1f} {y:.1f}) scale({scale:.5f} {-scale:.5f})"'
        if halo:  # a background-coloured outline keeps marker lines from running through the letters
            self.body.append(f'<g fill="{halo}" stroke="{halo}" stroke-width="{8 / scale:.0f}" {place}>'
                             + "".join(uses) + "</g>")
        self.body.append(f'<g fill="{fill}" {place}>' + "".join(uses) + "</g>")

    def paragraph(self, x, y, lines, size, fill, weight=400, anchor="start", leading=1.3):
        for n, line in enumerate(lines):
            self.text(x, y + n * size * leading, line, size, fill, weight, anchor)

    def rect(self, x, y, w, h, fill):
        self.body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"/>')

    def bar(self, x, y, w, h, fill):
        """A bar with both ends cut at 45 degrees; two in a row read as one linked to the next."""
        points = f"{x:.1f},{y:.1f} {x + w:.1f},{y:.1f} {x + w + h:.1f},{y + h:.1f} {x + h:.1f},{y + h:.1f}"
        self.body.append(f'<polygon points="{points}" fill="{fill}"/>')

    def line(self, x1, y1, x2, y2, stroke, width=3, dash=""):
        dash = f' stroke-dasharray="{dash}"' if dash else ""
        self.body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                         f'stroke="{stroke}" stroke-width="{width}"{dash}/>')

    def path(self, points, stroke, width=8):
        coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        self.body.append(f'<polyline points="{coords}" fill="none" stroke="{stroke}" stroke-width="{width}" '
                         'stroke-linejoin="round"/>')

    def circle(self, x, y, radius, fill, stroke, width=5):
        self.body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="{fill}" stroke="{stroke}" '
                         f'stroke-width="{width}"/>')

    def svg(self):
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in sorted(self.glyphs.items()))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
                f'width="{self.width}" height="{self.height}" role="img">'
                f"<title>{escape(self.title)}</title><defs>{defs}</defs>{''.join(self.body)}</svg>\n")
