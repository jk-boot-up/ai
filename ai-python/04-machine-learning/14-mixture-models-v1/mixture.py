"""A mixture of bell curves, learned by going back and forth: who belongs where, and where is each bell (EM)."""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Mixture:
    """Several bells on a line: the share of each, its middle, and its width."""

    share: np.ndarray
    middle: np.ndarray
    width: np.ndarray

    def heights(self, x: np.ndarray) -> np.ndarray:
        """How high each bell is at each place, one column for each bell."""
        z = (np.asarray(x, dtype=float)[:, None] - self.middle) / self.width
        return self.share * np.exp(-(z**2) / 2) / (self.width * np.sqrt(2 * np.pi))

    def belongs(self, x: np.ndarray) -> np.ndarray:
        """How likely each value comes from each bell. Every row adds up to 1."""
        h = self.heights(x)
        return h / h.sum(axis=1, keepdims=True)

    def fit_of(self, x: np.ndarray) -> float:
        """How well the bells explain the values, on average (log-likelihood). Higher is better."""
        return float(np.log(self.heights(x).sum(axis=1)).mean())


def improve(x: np.ndarray, belongs: np.ndarray, narrowest: float = 1e-3) -> Mixture:
    """New bells: each value counts for each bell as much as it belongs to it. O(values * bells)."""
    weight = belongs.sum(axis=0)
    middle = belongs.T @ x / weight
    width = np.sqrt((belongs * (x[:, None] - middle) ** 2).sum(axis=0) / weight)
    return Mixture(weight / len(x), middle, np.maximum(width, narrowest))


def history(x: np.ndarray, start: Mixture, rounds: int = 200, enough: float = 1e-7) -> list[Mixture]:
    """Goes back and forth until the fit does not get better any more."""
    steps = [start]
    for _ in range(rounds):
        steps.append(improve(x, steps[-1].belongs(x)))
        if steps[-1].fit_of(x) - steps[-2].fit_of(x) < enough:
            break
    return steps


def begin(x: np.ndarray, bells: int) -> Mixture:
    """Equal shares, middles spread over the values, and the same width for all."""
    return Mixture(np.full(bells, 1 / bells), np.quantile(x, (np.arange(bells) + 0.5) / bells), np.full(bells, x.std()))
