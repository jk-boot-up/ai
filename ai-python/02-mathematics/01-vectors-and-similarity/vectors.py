"""Vectors as lists of numbers: length, dot product, distance and the angle between two tastes."""

import math

Vector = list[float]


def dot(a: Vector, b: Vector) -> float:
    """The dot product: multiply place by place, and add everything up. O(n)."""
    if len(a) != len(b):
        raise ValueError(f"vectors of different lengths: {len(a)} and {len(b)}")
    return sum(x * y for x, y in zip(a, b, strict=True))


def length(a: Vector) -> float:
    """How long the arrow is, by the rule of Pythagoras."""
    return math.sqrt(dot(a, a))


def distance(a: Vector, b: Vector) -> float:
    """How far the tips of the two arrows are apart."""
    return length([x - y for x, y in zip(a, b, strict=True)])


def cosine(a: Vector, b: Vector) -> float:
    """1 for the same direction, 0 for nothing in common, -1 for opposite directions. The lengths do not matter."""
    lengths = length(a) * length(b)
    if lengths == 0:
        raise ValueError("a vector of zeros has no direction")
    return max(-1.0, min(1.0, dot(a, b) / lengths))


def most_alike(name: str, people: dict[str, Vector]) -> list[tuple[str, float]]:
    """All others, with the most similar one first. O(p * n) for p people."""
    others = ((other, cosine(people[name], taste)) for other, taste in people.items() if other != name)
    return sorted(others, key=lambda pair: -pair[1])
