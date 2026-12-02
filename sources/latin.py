"""Original additional Latin drawings and derived stroked/paired forms."""
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

from sources.lowercase import O_MASTERS, shoulder, stemmed_bowl

LATIN = {
    'Ʒ': (610, 'M85 690 H515 L285 390 C600 430 620 -10 300 -10 C180 -10 100 40 75 125'),
    'ʒ': (510, 'M80 510 H425 L240 280 C510 330 520 -210 240 -210 C150 -210 90 -180 65 -125'),
    '‹': (340, 'M255 490 L90 275 L255 60'),
    '›': (340, 'M85 490 L250 275 L85 60'),
    'Æ': (900, 'M65 0 L385 690 H825 M385 690 V0 H825 M215 270 H385 M385 355 H770'),
    'æ': (900, 'M97 421 C123 480 177 520 254 520 C350 520 407 463 420 366 V206 M420 282 C302 308 90 288 90 137 C90 48 155 -10 252 -10 C350 -10 411 49 424 162'),
    'Œ': (1000, 'M570 690 H325 C-15 690 -15 0 325 0 H570 V690 H930 M570 355 H870 M570 0 H930'),
    'œ': (960, O_MASTERS),
    'Þ': (620, 'M100 0 V690 M100 540 H315 C620 540 620 185 315 185 H100'),
    'þ': (600, stemmed_bowl(-220, 760)),
    'ð': (580, 'M480 285 C480 570 340 680 190 730 M240 645 L410 755 M480 270 C480 605 85 605 85 255 C85 -100 480 -100 480 270 Z'),
    'Ŋ': (720, 'M100 0 V690 M102 689 L618 1 M620 690 V-60 C620 -185 560 -220 455 -220'),
    'ŋ': (580, shoulder(540, descending=True)),
    'ĸ': (540, 'M100 0 V510 M440 510 L100 135 M260 305 L450 0'),
    'ẞ': (710, 'M100 0 V690 H390 L535 510 L360 345 C690 315 690 -75 355 20'),
    '¥': (640, 'M85 690 L320 335 L555 690 M320 335 V0 M100 312 H540 M100 137 H540'),
    '¤': (650, 'M325 538 C210 538 128 452 128 328 C128 204 210 118 325 118 C440 118 522 204 522 328 C522 452 440 538 325 538 Z M88 73 L190 180 M460 476 L562 583 M88 583 L190 476 M460 180 L562 73'),
    '¶': (620, 'M341 -130 V690 H268 C-15 690 -15 325 268 325 H341 M341 690 H518 V-130'),
    '†': (500, 'M250 -100 V730 M55 480 H445'),
    '‡': (500, 'M250 -100 V730 M55 480 H445 M55 150 H445'),
    '§': (620, 'M171 543 L408 404 C458 374 488 335 488 288 C488 231 466 179 443 147 L206 286 C156 316 126 355 126 402 C126 459 148 511 171 543 Z M171 543 C135 564 127 587 133 616 C146 672 212 700 302 700 C395 700 463 665 487 599 M443 147 C479 126 487 103 481 74 C468 18 402 -10 312 -10 C219 -10 151 25 127 91'),
}


def extend_latin(drawings, outline, stroke):
    """Use original base forms for related letters without importing outlines."""
    for char, stem in [('æ', 420), ('œ', 480)]:
        _, left = drawings[char]
        _, e = drawings['e']
        right = affinity.translate(e, xoff=stem-stroke/2-e.bounds[0])
        form = unary_union([left, right])
        drawings[char] = (round(form.bounds[2]+42), form)
    for char, base, path in [
        ('Ø', 'O', 'M100 -30 L650 730'), ('ø', 'o', 'M65 -35 L510 550'),
        ('Ð', 'D', 'M30 355 H355'), ('Đ', 'D', 'M30 355 H355'),
        ('đ', 'd', 'M330 625 H650'), ('Ħ', 'H', 'M35 565 H675'),
        ('ħ', 'h', 'M35 625 H320'), ('Ł', 'L', 'M35 240 L350 480'),
        ('ł', 'l', 'M15 265 L240 440'), ('Ŧ', 'T', 'M125 355 H485'),
        ('ŧ', 't', 'M35 285 H325'), ('¢', 'c', 'M285 -100 V640'),
        ('µ', 'u', 'M100 -210 V160'),
        ('Ǥ', 'G', 'M420 200 H715'),
    ]:
        width, base_shape = drawings[base]
        drawings[char] = (max(width, 35 + outline(path, stroke * .85).bounds[2]),
                          unary_union([base_shape, outline(path, stroke * .85)]))
    # The single-storey g takes its bar across the descending stem.
    _, g = drawings['g']
    right = g.bounds[2]
    bar = box(right-stroke-64, -48-.25*stroke, right+64, -48+.25*stroke)
    drawings['ǥ'] = (round(right+64+45), g.union(bar))
    for char, base in [('ı', 'i'), ('ȷ', 'j')]:
        width, original = drawings[base]
        drawings[char] = (width, original.intersection(box(-1000, -1000, 2000, 540)))
    width, dollar = drawings['$']
    bar = box(320-.30*stroke, -78, 320+.30*stroke, 793)
    drawings['$'] = (width, unary_union([dollar, bar]))
    width, pilcrow = drawings['¶']
    drawings['¶'] = (width, Polygon(pilcrow.exterior))
    # Long s follows the f crown without its crossbar.
    drawings['ſ'] = (355, outline('M135 0 V560 C135 680 200 730 285 730 H335', stroke))
    for char, left, right in [('Ĳ', 'I', 'J'), ('ĳ', 'i', 'j'), ('ŉ', '’', 'n')]:
        w1, a = drawings[left]; w2, b = drawings[right]
        drawings[char] = (w1 + w2, unary_union([a, affinity.translate(b, xoff=w1)]))
    for char, base in [('Ŀ', 'L'), ('ŀ', 'l')]:
        width, form = drawings[base]
        dot = Point(width + 55, 350).buffer(stroke / 2, quad_segs=16)
        drawings[char] = (width + 150, unary_union([form, dot]))
    for char, base in [('ª', 'a'), ('º', 'o')]:
        width, form = drawings[base]
        drawings[char] = (round(width * .65), affinity.translate(
            affinity.scale(form, .65, .65, origin=(0, 0)), yoff=370))
    for char, base in [('¡', '!'), ('¿', '?')]:
        width, form = drawings[base]
        # Inverted punctuation starts at x-height and descends below the baseline.
        form = affinity.rotate(form, 180, origin=(width / 2, 0))
        drawings[char] = (width, affinity.translate(form, yoff=540))
    for char, numerator, denominator in [('¼', '1', '4'), ('½', '1', '2'), ('¾', '3', '4')]:
        upper = affinity.translate(affinity.scale(drawings[numerator][1], .52, .52, origin=(0, 0)), yoff=365)
        lower = affinity.translate(affinity.scale(drawings[denominator][1], .52, .52, origin=(0, 0)), xoff=400)
        slash = outline('M220 -15 L530 710', stroke * .6)
        drawings[char] = (770, unary_union([upper, lower, slash]))
    width, percent = drawings['%']
    lower = min((ring for ring in percent.geoms if ring.interiors), key=lambda ring: ring.centroid.y)
    gap = round(58 - .12*stroke)
    circle = affinity.translate(lower, xoff=lower.bounds[2]-lower.bounds[0]+gap)
    drawings['‰'] = (round(circle.bounds[2]+width-percent.bounds[2]), unary_union([percent, circle]))
