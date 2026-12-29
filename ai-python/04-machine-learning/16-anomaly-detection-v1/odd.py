"""Finding what does not fit: far from the usual, or quickly alone in a forest of random cuts."""

from dataclasses import dataclass

import numpy as np


def usual(values: np.ndarray) -> tuple[float, float]:
    """The median, and the usual distance from it (MAD). A few crazy values cannot move them."""
    middle = float(np.median(values))
    return middle, float(np.median(np.abs(values - middle)))


def how_odd(values: np.ndarray, new: np.ndarray) -> np.ndarray:
    """How many usual distances a value is away from the median. For a bell curve, 1.4826 usual distances are one standard deviation."""
    middle, distance = usual(values)
    return np.abs(np.asarray(new, dtype=float) - middle) / (1.4826 * distance)


def expected_cuts(n: int) -> float:
    """How many random cuts it takes on average until one of n points is alone."""
    return 0.0 if n < 2 else 2 * (np.log(n - 1) + 0.5772156649) - 2 * (n - 1) / n


def cuts_until_alone(point: np.ndarray, others: np.ndarray, rng: np.random.Generator, limit: int) -> float:
    """Cuts the points at random places, always keeps the side of `point`, and counts until it is alone."""
    cuts = 0
    while len(others) > 1 and cuts < limit:
        low, high = others.min(axis=0), others.max(axis=0)
        open_columns = np.flatnonzero(high > low)
        if len(open_columns) == 0:
            break
        c = rng.choice(open_columns)
        place = rng.uniform(low[c], high[c])
        others = others[(others[:, c] < place) == (point[c] < place)]
        cuts += 1
    return cuts + expected_cuts(len(others))


@dataclass
class Isolation:
    """Asks many times how quickly a point is alone. The answer lies between 0 and 1; clearly above 0.6 is odd."""

    rounds: int = 100
    sample: int = 64
    seed: int = 0

    def fit(self, X: np.ndarray) -> Isolation:
        self.X = X
        return self

    def score(self, points: np.ndarray) -> np.ndarray:
        """O(points * rounds * sample). The library builds the trees once and is much faster."""
        rng = np.random.default_rng(self.seed)
        size = min(self.sample, len(self.X))
        limit = int(np.ceil(np.log2(size)))
        samples = [self.X[rng.choice(len(self.X), size, replace=False)] for _ in range(self.rounds)]
        cuts = np.array([[cuts_until_alone(p, np.vstack([s, p]), rng, limit) for s in samples] for p in points])
        return 2.0 ** (-cuts.mean(axis=1) / expected_cuts(size))
