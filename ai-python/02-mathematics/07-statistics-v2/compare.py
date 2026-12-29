"""The same question with SciPy: tests, ranges, and how many visitors are needed."""

from dataclasses import dataclass

import numpy as np
from scipy import stats


@dataclass(frozen=True)
class Answer:
    difference: float
    luck: float
    low: float
    high: float


def compare_rates(bought_old: int, n_old: int, bought_new: int, n_new: int, sure: float = 0.95) -> Answer:
    """Compares two shares with the exact test of Fisher, and gives the range of the difference."""
    table = [[bought_new, n_new - bought_new], [bought_old, n_old - bought_old]]
    luck = float(stats.fisher_exact(table).pvalue)
    p, q = bought_old / n_old, bought_new / n_new
    error = np.sqrt(p * (1 - p) / n_old + q * (1 - q) / n_new)
    z = stats.norm.ppf((1 + sure) / 2)
    return Answer(q - p, luck, q - p - z * error, q - p + z * error)


def compare_amounts(old: np.ndarray, new: np.ndarray) -> Answer:
    """Compares two averages with the test of Welch, which allows a different spread in each group."""
    result = stats.ttest_ind(new, old, equal_var=False)
    low, high = result.confidence_interval()
    return Answer(float(new.mean() - old.mean()), float(result.pvalue), float(low), float(high))


def visitors_needed(p: float, q: float, power: float = 0.8, alarm: float = 0.05) -> int:
    """How many visitors each page needs, so that a true difference from p to q is noticed in `power` of all tests."""
    if p == q:
        raise ValueError("a difference of zero can never be found")
    z = stats.norm.ppf(1 - alarm / 2) + stats.norm.ppf(power)
    return int(np.ceil(z**2 * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2))


def noticed(p: float, q: float, n: int, tests: int, seed: int) -> float:
    """Plays many tests with n visitors each, and returns how many of them notice the difference."""
    rng = np.random.default_rng(seed)
    old, new = rng.binomial(n, p, tests), rng.binomial(n, q, tests)
    return float(np.mean([compare_rates(int(a), n, int(b), n).luck < 0.05 for a, b in zip(old, new, strict=True)]))
