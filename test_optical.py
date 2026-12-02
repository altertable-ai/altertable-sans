"""Optical regressions measured on the shipped, shaped outlines."""
from pathlib import Path
import unittest

from fontTools.ttLib import TTFont
from shapely import affinity
from shapely.geometry import LineString
from shapely.ops import unary_union

from test_latin import contours, shape


class OpticalDrawing(unittest.TestCase):
    def test_round_lowercase_balances_the_e(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                glyphs = font['glyf']
                cmap = font.getBestCmap()
                e = glyphs[cmap[ord('e')]]
                for char in 'bdopqþ':
                    g = glyphs[cmap[ord(char)]]
                    self.assertLessEqual(g.xMax-g.xMin, 1.045*(e.xMax-e.xMin), (path, char))

    def test_heavy_shoulders_separate_at_the_stem(self):
        for style in ('SemiBold', 'Bold'):
            with TTFont(f'fonts/AltertableSansText-{style}.ttf') as font:
                for char in 'hmnu':
                    exterior, = contours(font, font.getBestCmap()[ord(char)])
                    y = 40 if char == 'u' else 500
                    bands = exterior.intersection(LineString([(-100, y), (1100, y)]))
                    runs = sorted(part.bounds for part in getattr(bands, 'geoms', [bands]))
                    self.assertEqual(len(runs), 3 if char == 'm' else 2, (style, char))
                    for left, right in zip(runs, runs[1:]):
                        self.assertGreaterEqual(right[0]-left[2], 15, (style, char))

    def test_j_and_y_descenders_follow_the_p(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                glyphs = font['glyf']
                cmap = font.getBestCmap()
                depth = glyphs[cmap[ord('p')]].yMin
                for char in 'jȷy':
                    self.assertAlmostEqual(glyphs[cmap[ord(char)]].yMin, depth, delta=6,
                                           msg=(path, char))

    def test_heavy_f_and_t_have_a_visible_left_crossbar(self):
        with TTFont('fonts/AltertableSansText-Bold.ttf') as font:
            for char in 'ft':
                exterior, = contours(font, font.getBestCmap()[ord(char)])
                stem, bar = (exterior.intersection(LineString([(-100, y), (800, y)]))
                             for y in (300, 490))
                self.assertGreaterEqual(stem.bounds[0]-bar.bounds[0], 45, char)

    def test_e_and_a_have_comparable_ink_widths(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                a, e = (font['glyf'][font.getBestCmap()[ord(c)]] for c in 'ae')
                self.assertLessEqual(e.xMax-e.xMin, 1.05*(a.xMax-a.xMin), path)

    def test_heavy_e_crossbar_matches_the_a_bowl(self):
        for style in ('SemiBold', 'Bold'):
            path = Path('fonts') / f'AltertableSansText-{style}.ttf'
            with TTFont(path) as font:
                bars = []
                for char in 'ae':
                    rings = contours(font, font.getBestCmap()[ord(char)])
                    outer, = (r for r in rings if not r.exterior.is_ccw)
                    eye, = (r for r in rings if r.exterior.is_ccw)
                    x = eye.centroid.x
                    bands = outer.difference(eye).intersection(LineString([(x, -20), (x, 560)]))
                    bars.append(sorted(bands.geoms, key=lambda b: b.centroid.y)[1].length)
                self.assertLessEqual(bars[1], bars[0], style)

    def test_single_storey_g_tail_carries_the_weight_of_its_bowl(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                rings = contours(font, font.getBestCmap()[ord('g')])
                outer, = [r for r in rings if not r.exterior.is_ccw]
                holes = [r for r in rings if r.exterior.is_ccw]
                self.assertEqual(len(holes), 1, path)
                x = holes[0].centroid.x
                ink = outer.difference(holes[0])
                bands = sorted(ink.intersection(LineString([(x, -300), (x, 600)])).geoms,
                               key=lambda line: line.bounds[1])
                self.assertEqual(len(bands), 3, path)
                self.assertGreaterEqual(bands[0].length, .92*bands[-1].length, path)

    def test_barred_g_crosses_the_descender(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                plain, barred = (max(contours(font, font.getBestCmap()[ord(c)]), key=lambda r: r.area)
                                 for c in 'gǥ')
                for y, low, high in ((-48, 45, 115), (280, -1, 1)):
                    line = LineString([(-200, y), (1000, y)])
                    extra = barred.intersection(line).bounds[2] - plain.intersection(line).bounds[2]
                    self.assertTrue(low <= extra <= high, (path, y, extra))

    def test_r_sets_closer_against_a_round_than_a_stem(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                for pair in ('ro', 're', 'rc'):
                    advance = shape(path, pair)[0][1]
                    self.assertLessEqual(advance+20, shape(path, 'rn')[0][1], (path, pair))
                    if not font['head'].macStyle & 2:
                        r = font['glyf'][font.getBestCmap()[ord('r')]]
                        self.assertTrue(-12 <= advance-r.xMax <= 10, (path, pair))

    def test_acute_rises_more_than_it_runs(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                accent, = contours(font, font.getBestCmap()[0x0301])
                height = accent.bounds[3]-accent.bounds[1]
                xs = [accent.intersection(LineString([(-300, height*t), (300, height*t)])).centroid.x
                      for t in (.25, .75)]
                self.assertTrue(.55 <= (xs[1]-xs[0])/(.5*height) <= 1, path)

    def test_ring_accent_keeps_a_round_counter(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                rings = contours(font, font.getBestCmap()[0x030a])
                hole, = [ring for ring in rings if ring.exterior.is_ccw]
                x0, y0, x1, y1 = hole.bounds
                self.assertGreaterEqual(y1-y0, 85, path)
                self.assertAlmostEqual(x1-x0, y1-y0, delta=5, msg=path)

    def test_currency_bars_keep_a_visible_gap(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                for char, x, low, high in [('€', 383, 190, 500), ('¥', 186, 90, 390)]:
                    exterior, = contours(font, font.getBestCmap()[ord(char)])
                    bars = exterior.intersection(LineString([(x, low), (x, high)]))
                    lower, upper = sorted(bars.geoms, key=lambda line: line.bounds[1])
                    self.assertGreaterEqual(upper.bounds[1]-lower.bounds[3], 48, (path, char))

    def test_dollar_stem_extends_at_both_ends(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                glyph = font['glyf'][font.getBestCmap()[ord('$')]]
                self.assertLessEqual(glyph.yMin, -70, path)
                self.assertGreaterEqual(glyph.yMax, 790, path)

    def test_flat_cap_crowns_align(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                for char in 'AM':
                    self.assertEqual(font['glyf'][font.getBestCmap()[ord(char)]].yMax, 720, (path, char))

    def test_heavy_e_eye_survives_in_the_ligatures(self):
        for path in Path('fonts').glob('*Bold*.ttf'):
            with TTFont(path) as font:
                for char in 'eæœ':
                    rings = contours(font, font.getBestCmap()[ord(char)])
                    eye = max((r for r in rings if r.exterior.is_ccw), key=lambda r: r.centroid.x)
                    x = eye.centroid.x
                    height = eye.intersection(LineString([(x, 0), (x, 600)])).length
                    self.assertGreaterEqual(height, 100, (path, char))

    def test_upper_accent_follows_the_L_stem(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                rings = contours(font, font.getBestCmap()[ord('Ĺ')])
                accent, base = sorted(rings, key=lambda r: r.area)
                stem = base.intersection(LineString([(-200, 710), (1200, 710)]))
                slope = .1763 if font['head'].macStyle & 2 else 0
                center = stem.centroid.x + slope*(accent.centroid.y-710)
                self.assertAlmostEqual(accent.centroid.x, center, delta=8, msg=path)

    def test_rounds_have_editable_quadratic_arcs(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                for char in 'OoSg069':
                    glyph = font['glyf'][font.getBestCmap()[ord(char)]]
                    self.assertTrue(any(flag & 1 == 0 for flag in glyph.flags), (path, char))
                self.assertLess(len(font['glyf'][font.getBestCmap()[ord('O')]].flags), 64)

    def test_pound_and_braces_stay_in_their_cells(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                for char in '£{}':
                    name = font.getBestCmap()[ord(char)]
                    advance, left = font['hmtx'][name]
                    right = advance - font['glyf'][name].xMax
                    self.assertGreaterEqual(min(left, right), 25, (path, char))

    def test_section_sign_has_daylight_across_its_waist(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                rings = contours(font, font.getBestCmap()[ord('§')])
                hole, = [ring for ring in rings if ring.exterior.is_ccw]
                x = hole.centroid.x
                height = hole.intersection(LineString([(x, -200), (x, 900)])).length
                self.assertGreater(height, 82, path)

    def test_straight_capital_sides_follow_the_H(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                if font['head'].macStyle & 2:
                    continue
                expected = font['hmtx'][font.getBestCmap()[ord('H')]][1]
                for char in 'BDEFLMN':
                    left = font['hmtx'][font.getBestCmap()[ord(char)]][1]
                    self.assertAlmostEqual(left, expected, delta=7, msg=(path, char))

    def test_comma_descends_below_its_dot_at_every_weight(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                for char in ',;':
                    glyph = font['glyf'][font.getBestCmap()[ord(char)]]
                    self.assertLessEqual(glyph.yMin, -90, (path, char))

    def test_f_crown_clears_accented_i(self):
        for path in Path('fonts').glob('*.ttf'):
            with TTFont(path) as font:
                for pair in ('fĭ', 'fî', 'fï', 'fĩ', 'fī'):
                    (a, advance, _, _), (b, _, dx, dy) = shape(path, pair)
                    left = unary_union(contours(font, font.getGlyphName(a)))
                    right = affinity.translate(unary_union(contours(font, font.getGlyphName(b))),
                                               xoff=advance+dx, yoff=dy)
                    self.assertGreaterEqual(left.distance(right), 8, (path, pair))
