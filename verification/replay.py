"""Exact corroboration of the three-piece construction and sample invariants."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def area_twice(poly):
    return sum(x * v - y * u for (x, y), (u, v) in edges(poly))


def left_of(a, b, point):
    return (b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0])


def counterclockwise(poly):
    return poly if area_twice(poly) >= 0 else poly[::-1]


def clip(poly, boundary):
    """Intersect a convex polygon with the left half-planes of a convex boundary."""
    for left, right in edges(counterclockwise(boundary)):
        kept = []
        for a, b in edges(poly):
            da, db = left_of(left, right, a), left_of(left, right, b)
            if da >= 0:
                kept.append(a)
            if (da < 0) != (db < 0):
                t = da / (da - db)
                kept.append(tuple(x + t * (y - x) for x, y in zip(a, b)))
        poly = kept
    return poly


def check_tiling(outline, pieces):
    for piece in pieces:
        oriented = counterclockwise(piece)
        assert all(left_of(a, b, p) >= 0 for a, b in edges(oriented) for p in oriented)
        assert all(left_of(a, b, p) >= 0 for a, b in edges(counterclockwise(outline)) for p in piece)
    assert sum(abs(area_twice(piece)) for piece in pieces) == abs(area_twice(outline))
    assert all(area_twice(clip(a, b)) == 0 for a, b in combinations(pieces, 2))


def rotate(point, pivot, turn):
    if turn == 0:
        return point
    x, y = point[0] - pivot[0], point[1] - pivot[1]
    assert turn in (-1, 1)
    return pivot[0] - turn * y, pivot[1] + turn * x


def grouped_lengths(polygons, origin):
    """Use keys (distance squared, radical) and exact rational coefficients."""
    sums = defaultdict(Fraction)
    for polygon in polygons:
        for (x, y), (u, v) in edges(counterclockwise(polygon)):
            dx, dy = u - x, v - y
            norm_squared = dx * dx + dy * dy
            signed = (x - origin[0]) * dy - (y - origin[1]) * dx
            if signed:
                radicand = norm_squared.numerator * norm_squared.denominator
                factor = max(j for j in range(1, isqrt(radicand) + 1) if radicand % (j * j) == 0)
                key = signed * signed / norm_squared, radicand // (factor * factor)
                sums[key] += Fraction(factor if signed > 0 else -factor, norm_squared.denominator)
    return {key: coefficient for key, coefficient in sums.items() if coefficient}


def reflect(point, origin):
    x, y = point[0] - origin[0], point[1] - origin[1]
    return origin[0] + (7*x + 24*y)/25, origin[1] + (24*x - 7*y)/25


def main():
    geometry = json.loads((HERE / "geometry.json").read_text())
    embedded = re.search(
        r'<script id="geometry" type="application/json">\s*(.*?)\s*</script>',
        (HERE.parent / "visual" / "guide.html").read_text(), re.S,
    )
    assert embedded and json.loads(embedded.group(1)) == geometry
    vertices = {name: tuple(map(Fraction, point)) for name, point in geometry["vertices"].items()}

    def polygon(word):
        return [vertices[label] for label in word]

    house = polygon(geometry["house"])
    square = polygon(geometry["square"])
    pieces, images = [], []
    for spec in geometry["pieces"]:
        piece = polygon(spec["source"])
        image = polygon(spec["target"])
        pivot = vertices.get(spec["pivot"])
        assert [rotate(p, pivot, spec["turn"]) for p in piece] == image
        pieces.append(piece)
        images.append(image)
    lengths = []
    for a, b in edges(square):
        lengths.append(tuple(y - x for x, y in zip(a, b)))
    assert all(sum(x*x for x in side) == 5 for side in lengths)
    assert all(sum(x*y for x, y in zip(a, b)) == 0 for a, b in edges(lengths))
    assert area_twice(house) == area_twice(square) == 10
    check_tiling(house, pieces)
    check_tiling(square, images)

    for a, b in ((0,0), (Fraction(2,7),Fraction(-3,5)), (24,31)):
        origin = Fraction(a), Fraction(b)
        assert grouped_lengths(pieces, origin) == grouped_lengths([house], origin)
        assert grouped_lengths(images, origin) == grouped_lengths([square], origin)
        assert grouped_lengths([[reflect(p, origin) for p in house]], origin) == grouped_lengths([house], origin)

    print("PASS exact rotations and area-5 house/square tilings")
    print("PASS signed edge groups on three sample arrangements and a pure reflection")
    print("PASS explorer geometry matches the exact construction data")


if __name__ == "__main__":
    main()
