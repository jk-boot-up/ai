"""How long will the bus take? Many trips, their shape, and what a small sample can tell."""

import numpy as np


def trips(n: int, rng: np.random.Generator) -> np.ndarray:
    """Minutes of n bus trips: ten traffic lights, and at each one the bus waits between 0 and 2 minutes, plus 20 minutes of driving."""
    return 20 + rng.uniform(0, 2, size=(n, 10)).sum(axis=1)


def summary(values: np.ndarray) -> tuple[float, float]:
    """The mean, and the standard deviation: how far values usually lie from the mean."""
    mean = values.sum() / len(values)
    return float(mean), float(np.sqrt(((values - mean) ** 2).sum() / len(values)))


def share_within(values: np.ndarray, deviations: float) -> float:
    """Which part of the values lies at most so many standard deviations from the mean."""
    mean, deviation = summary(values)
    return float((np.abs(values - mean) <= deviations * deviation).mean())


def bell(x: np.ndarray, mean: float, deviation: float) -> np.ndarray:
    """The height of the bell curve, also called the normal distribution."""
    return np.exp(-0.5 * ((x - mean) / deviation) ** 2) / (deviation * np.sqrt(2 * np.pi))


def spread_of_averages(size: int, repeats: int, rng: np.random.Generator) -> float:
    """Asks `size` passengers for their time, takes the average, and repeats. How much do these averages differ?"""
    averages = trips(size * repeats, rng).reshape(repeats, size).mean(axis=1)
    return summary(averages)[1]


def draw(chances: dict[str, float], n: int, rng: np.random.Generator) -> dict[str, int]:
    """Draws n times from a list of things with different chances, with the numbers from 0 to 1 laid out as a ruler."""
    names = list(chances)
    ends = np.cumsum([chances[name] for name in names])
    if not np.isclose(ends[-1], 1):
        raise ValueError("the chances have to add up to 1")
    places = np.minimum(np.searchsorted(ends, rng.random(n), side="right"), len(names) - 1)
    return {name: int((places == i).sum()) for i, name in enumerate(names)}
