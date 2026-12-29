"""Walking downhill step by step, until the ground is flat."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Walk:
    """The places visited, and how the walk ended: "arrived", "too slow" or "ran away"."""

    places: list[float]
    ended: str

    @property
    def steps(self) -> int:
        return len(self.places) - 1


def descend(slope: Callable[[float], float], start: float, rate: float, most: int = 1000, flat: float = 1e-3) -> Walk:
    """Goes against the slope: new place = old place - rate * slope. Stops where it is flat, or after `most` steps."""
    places = [start]
    for _ in range(most):
        s = slope(places[-1])
        if abs(s) < flat:
            return Walk(places, "arrived")
        places.append(places[-1] - rate * s)
        if abs(places[-1]) > 1e6:
            return Walk(places, "ran away")
    return Walk(places, "too slow")


def profit(price: float) -> float:
    """The profit of a day at the lemonade stand: 100 - 20 * price cups are sold, and each costs 1 to make."""
    return (price - 1) * (100 - 20 * price)


def loss_slope(price: float) -> float:
    """The slope of the loss. The loss is the profit with a minus sign, so its lowest place is the best price."""
    return 40 * price - 120
