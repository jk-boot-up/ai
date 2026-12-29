"""How steep is it here? The slope of a curve, and the gradient of a landscape."""

from collections.abc import Callable

Point = list[float]


def slope(f: Callable[[float], float], x: float, step: float = 1e-5) -> float:
    """Measures how much f changes around x: a tiny step to both sides, up divided by along. Costs two calls of f."""
    return (f(x + step) - f(x - step)) / (2 * step)


def gradient(f: Callable[[Point], float], point: Point, step: float = 1e-5) -> Point:
    """One slope for each direction, while all others stand still. Costs two calls of f for each number of the point."""
    out = []
    for i in range(len(point)):
        ahead, behind = list(point), list(point)
        ahead[i] += step
        behind[i] -= step
        out.append((f(ahead) - f(behind)) / (2 * step))
    return out


def chain(outer_slope: float, inner_slope: float) -> float:
    """The chain rule: if y changes 3 times as fast as x, and z 2 times as fast as y, then z changes 6 times as fast as x."""
    return outer_slope * inner_slope


def hill(x: float) -> float:
    """The height of the path in metres, x hundred metres from the village. Its lowest place is at 3."""
    return (x - 3) ** 2 + 1


def valley(point: Point) -> float:
    """A landscape: steeper towards the north than towards the east, with its lowest place at (0, 0)."""
    east, north = point
    return east**2 + 3 * north**2
