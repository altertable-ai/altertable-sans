"""Punctuation in final em coordinates, with the family's square dot and cut tail."""
from shapely import affinity
from shapely.geometry import Polygon, box
from shapely.ops import unary_union


def add_punctuation(drawings, stroke):
    # The dot needs a little more ink than a thin stem at interface sizes.
    side = round(24 + .86*stroke)
    half = side/2
    dot = box(-half, 0, half, side)
    comma = Polygon([(-half, side), (half, side), (half, 5),
                     (-.20*side, -96), (-.55*side, -83), (-.14*side, 0), (-half, 0)])

    def place(form, x, y=0):
        return affinity.translate(form, xoff=x, yoff=y)

    high = 492-side
    for char, form in (('.', dot), (',', comma), (':', unary_union([dot, place(dot, 0, high)])),
                       (';', unary_union([comma, place(dot, 0, high)])), ('·', place(dot, 0, 284-half))):
        drawings[char] = (250, place(form, 125))
    drawings['…'] = (750, unary_union([place(dot, x) for x in (125, 375, 625)]))
    for char, center in (('!', 135), ('?', 275)):
        width, form = drawings[char]
        drawings[char] = (width, unary_union([form, place(dot, center)]))

    # Paired quotation marks share the comma's cut but have their own scale
    # and spacing. Rotate the opening mark about its ink centre.
    closing = affinity.scale(comma, .89, .93, origin=(0, 0))
    closing = place(closing, 0, 747-closing.bounds[3])
    opening = affinity.rotate(closing, 180, origin='center')
    for single, double, form in [('‘', '“', opening), ('’', '”', closing), ('‚', '„', comma)]:
        drawings[single] = (228, place(form, 114))
        drawings[double] = (384, unary_union([place(form, x) for x in (105, 279)]))
    drawings['ʻ'] = drawings['‘']

    for char, center in (('i', 125), ('j', 155)):
        width, form = drawings[char]
        tittle = box(center-side/2, 755-side, center+side/2, 755)
        drawings[char] = (width, unary_union([form, tittle]))
