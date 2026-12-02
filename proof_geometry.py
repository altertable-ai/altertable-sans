"""Measure the drawn TrueType outline, including implied on-curve points."""
from math import ceil, hypot, sqrt

from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon


class ContourPen(BasePen):
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.rings = []

    def _moveTo(self, point):
        self.points = [point]

    def _lineTo(self, point):
        self.points.append(point)

    def _qCurveToOne(self, control, end):
        start = self.points[-1]
        bend = hypot(start[0]-2*control[0]+end[0], start[1]-2*control[1]+end[1])
        # Maximum deviation from a chord is |P0 - 2P1 + P2| / (4n²).
        steps = max(1, ceil(sqrt(bend / (4*.15))))
        for i in range(1, steps+1):
            t = i/steps
            self.points.append(tuple((1-t)**2*a + 2*t*(1-t)*b + t*t*c
                                     for a, b, c in zip(start, control, end)))

    def _closePath(self):
        self.rings.append(Polygon(self.points))


def contours(font, name):
    glyphs = font.getGlyphSet()
    pen = ContourPen(glyphs)
    glyphs[name].draw(pen)
    return pen.rings
