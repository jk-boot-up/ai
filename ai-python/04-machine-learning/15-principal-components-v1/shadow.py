"""Principal components: turn the lamp until the shadow shows as much as possible."""

from dataclasses import dataclass

import numpy as np


def spread_along(X: np.ndarray, direction: np.ndarray) -> float:
    """How far the points are spread out if we only look along one direction (variance)."""
    d = np.asarray(direction, dtype=float)
    return float(((X - X.mean(axis=0)) @ (d / np.linalg.norm(d))).var())


def strongest(C: np.ndarray, rounds: int = 1000, tiny: float = 1e-13) -> tuple[np.ndarray, float]:
    """The direction that a matrix stretches most, by applying it again and again (power iteration)."""
    v = np.random.default_rng(0).normal(size=len(C))
    v /= np.linalg.norm(v)
    for _ in range(rounds):
        new = C @ v
        length = np.linalg.norm(new)
        if length < tiny:
            return v, 0.0
        new /= length
        done = np.linalg.norm(new - v) < tiny
        v = new
        if done:
            break
    return v if v[np.abs(v).argmax()] > 0 else -v, float(v @ C @ v)


@dataclass
class Shadow:
    """The best few directions, the middle of the data, and the spread along each direction."""

    keep: int

    def fit(self, X: np.ndarray) -> Shadow:
        """O(rows * columns²) for the table of relations, then the strongest direction, then the next one without it."""
        self.middle = X.mean(axis=0)
        Z = X - self.middle
        C = Z.T @ Z / len(X)
        self.all_spread = float(np.trace(C))
        found = []
        for _ in range(self.keep):
            direction, spread = strongest(C)
            found.append((direction, spread))
            C = C - spread * np.outer(direction, direction)
        self.directions = np.array([d for d, _ in found])
        self.spread = np.array([s for _, s in found])
        return self

    @property
    def share(self) -> np.ndarray:
        """Which part of everything each direction shows."""
        return self.spread / self.all_spread

    def flatten(self, X: np.ndarray) -> np.ndarray:
        """The shadow: a few numbers in place of many."""
        return (X - self.middle) @ self.directions.T

    def rebuild(self, few: np.ndarray) -> np.ndarray:
        """Back from the shadow to the thing, as well as possible."""
        return few @ self.directions + self.middle
