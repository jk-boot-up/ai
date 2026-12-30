"""Different ways down the same hill: plain steps, a rolling ball, own step sizes, and Adam, which does both."""

from collections.abc import Callable
from dataclasses import dataclass, field

import numpy as np

Slope = Callable[[np.ndarray], np.ndarray]


@dataclass
class Plain:
    """Takes a step against the slope. O(weights), and remembers nothing."""

    rate: float

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        return w - self.rate * slope


@dataclass
class Ball:
    """Momentum: rolls on, and the slope only changes its speed."""

    rate: float
    keep: float = 0.9
    speed: np.ndarray | float = 0.0

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        self.speed = self.keep * self.speed + slope
        return w - self.rate * self.speed


@dataclass
class OwnSteps:
    """RMSprop: every weight gets its own step size. Where it is usually steep, the steps are small."""

    rate: float
    keep: float = 0.99
    steep: np.ndarray | float = 0.0

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        self.steep = self.keep * self.steep + (1 - self.keep) * slope**2
        return w - self.rate * slope / (np.sqrt(self.steep) + 1e-8)


@dataclass
class Adam:
    """A rolling ball with its own step size for every weight. At the beginning, both memories are still empty, and that is corrected."""

    rate: float
    keep: float = 0.9
    keep_steep: float = 0.999
    speed: np.ndarray | float = 0.0
    steep: np.ndarray | float = 0.0
    count: int = field(default=0)

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        self.count += 1
        self.speed = self.keep * self.speed + (1 - self.keep) * slope
        self.steep = self.keep_steep * self.steep + (1 - self.keep_steep) * slope**2
        speed, steep = self.speed / (1 - self.keep**self.count), self.steep / (1 - self.keep_steep**self.count)
        return w - self.rate * speed / (np.sqrt(steep) + 1e-8)


def valley(w: np.ndarray) -> float:
    """A long and narrow valley: fifty times steeper across than along."""
    return float((w[0] ** 2 + 50 * w[1] ** 2) / 2)


def valley_slope(w: np.ndarray) -> np.ndarray:
    return np.array([w[0], 50 * w[1]])


def walk(way, slope: Slope, start: tuple[float, float], steps: int) -> np.ndarray:
    """All places on the way down."""
    path = [np.array(start, dtype=float)]
    for _ in range(steps):
        path.append(way.step(path[-1], slope(path[-1])))
    return np.array(path)


def steps_needed(path: np.ndarray, height: Callable[[np.ndarray], float], goal: float = 0.01) -> int | None:
    """The first step from which on it stays below the goal. None if it never does."""
    above = np.flatnonzero([not height(w) < goal for w in path])
    last = int(above[-1]) if len(above) else -1
    return last + 1 if last + 1 < len(path) else None
