"""A straight line through points: the exact way, and the way downhill."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    """price = slope * size + start"""

    slope: float
    start: float

    def price(self, size: float) -> float:
        return self.slope * size + self.start


def loss(line: Line, sizes: list[float], prices: list[float]) -> float:
    """The mean of the squared mistakes. Large mistakes count much more than small ones."""
    return sum((line.price(x) - y) ** 2 for x, y in zip(sizes, prices, strict=True)) / len(sizes)


def exact(sizes: list[float], prices: list[float]) -> Line:
    """The best line, worked out directly: how size and price vary together, divided by how the size varies. O(n)."""
    mx, my = sum(sizes) / len(sizes), sum(prices) / len(prices)
    spread = sum((x - mx) ** 2 for x in sizes)
    if spread == 0:
        raise ValueError("all sizes are the same: no line can be found")
    slope = sum((x - mx) * (y - my) for x, y in zip(sizes, prices, strict=True)) / spread
    return Line(slope, my - slope * mx)


def downhill(sizes: list[float], prices: list[float], rate: float = 0.1, steps: int = 200) -> list[Line]:
    """Gradient descent, returning the line after each step. O(steps * n).

    The sizes are brought to a small scale first, around 0. Otherwise one direction would be far steeper than the other.
    """
    n = len(sizes)
    mx = sum(sizes) / n
    scale = (sum((x - mx) ** 2 for x in sizes) / n) ** 0.5
    small = [(x - mx) / scale for x in sizes]
    a = b = 0.0
    lines = []
    for _ in range(steps + 1):
        lines.append(Line(a / scale, b - a * mx / scale))
        mistakes = [a * x + b - y for x, y in zip(small, prices, strict=True)]
        a -= rate * 2 * sum(m * x for m, x in zip(mistakes, small, strict=True)) / n
        b -= rate * 2 * sum(mistakes) / n
    return lines


def explained(line: Line, sizes: list[float], prices: list[float]) -> float:
    """R squared: 1 if the line hits every point, 0 if it is no better than always saying the average price."""
    mean = sum(prices) / len(prices)
    return 1 - loss(line, sizes, prices) / loss(Line(0, mean), sizes, prices)
