"""Fit monotone TrueType quadratics to the unrounded boundaries of expanded strokes."""
import math

# All distances are in the family's 1000-unit em, before integer rounding.
FIT_ERROR = 0.55
CORNER_COSINE = math.cos(math.radians(22))


def dot(a, b):
    return a.real*b.real + a.imag*b.imag


def cross(a, b):
    return a.real*b.imag - a.imag*b.real


def grid(point):
    return round(point.real), round(point.imag)


def quadratic_control(points, start_tangent, end_tangent):
    """Intersect the two tangents, then check deviation normal to the chord."""
    first, last = points[0], points[-1]
    chord = last - first
    determinant = cross(start_tangent, end_tangent)
    if abs(determinant) < 1e-6:
        return None
    control = first + start_tangent * (cross(chord, end_tangent) / determinant)
    # Extrema are explicit knots. Controls must stay inside the monotone span,
    # including after grid rounding, so bounds and bearings remain exact.
    for a, b, value in ((first.real, last.real, control.real),
                        (first.imag, last.imag, control.imag)):
        if not min(a, b)-1e-6 <= value <= max(a, b)+1e-6:
            return None
    length = abs(chord)
    axis = chord / length
    c = dot(control-first, axis) / length
    height = cross(axis, control-first)
    for point in points[1:-1]:
        u = max(0, min(1, dot(point-first, axis) / length))
        # Invert the projected quadratic to compare at the same chord position.
        divisor = c + math.sqrt(max(0, c*c + (1-2*c)*u))
        t = u/divisor if divisor else 0
        if abs(2*t*(1-t)*height - cross(axis, point-first)) > FIT_ERROR:
            return None
    return control


def draw_ring(pen, ring):
    """Keep corners, straight edges and extrema, subdividing curved spans as needed."""
    points = [complex(x, y) for x, y in ring.coords[:-1]]
    count = len(points)
    edges = [points[(i+1) % count]-p for i, p in enumerate(points)]
    lengths = list(map(abs, edges))
    units = [edge/length for edge, length in zip(edges, lengths)]
    corners = [dot(units[i-1], units[i]) < CORNER_COSINE for i in range(count)]
    straights = [length > 18 and length > 3.5 * min(lengths[i-1], lengths[(i+1) % count])
                 for i, length in enumerate(lengths)]
    knots = []
    incoming, outgoing = [], []
    for i, after in enumerate(units):
        before = units[i-1]
        # A long run in the sampled source is a straight segment. Preserve its
        # exact endpoints even when it meets a bowl tangentially.
        straight_in, straight_out = straights[i-1], straights[i]
        x_extreme = before.real*after.real <= 0 and before.real != after.real
        y_extreme = before.imag*after.imag <= 0 and before.imag != after.imag
        if corners[i] or straight_in or straight_out or x_extreme or y_extreme:
            knots.append(i)
        tangent = before*lengths[i] + after*lengths[i-1]
        if straight_in:
            tangent = before
        elif straight_out:
            tangent = after
        if x_extreme:
            tangent = complex(0, tangent.imag)
        if y_extreme:
            tangent = complex(tangent.real, 0)
        incoming.append(before if corners[i] else tangent)
        outgoing.append(after if corners[i] else tangent)

    def span(start, end):
        arc = loop[start:end+1]
        chord = arc[-1]-arc[0]
        if not chord:
            return
        if len(arc) == 2:
            if grid(arc[0]) != grid(arc[-1]):
                pen.lineTo(grid(arc[-1]))
            return
        control = quadratic_control(arc, outgoing[start % count], incoming[end % count])
        if control is not None and abs(cross(chord, control-arc[0])) > .5*abs(chord):
            pen.qCurveTo(grid(control), grid(arc[-1]))
            return
        if all(abs(cross(chord, p-arc[0])) <= FIT_ERROR*abs(chord) for p in arc[1:-1]):
            if grid(arc[0]) != grid(arc[-1]):
                pen.lineTo(grid(arc[-1]))
            return
        mid = (start+end)//2
        span(start, mid)
        span(mid, end)

    loop = points + points
    pen.moveTo(grid(points[knots[0]]))
    for start, end in zip(knots, knots[1:] + [knots[0]+count]):
        span(start, end)
    pen.closePath()
