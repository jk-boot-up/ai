"""Bigger model or more text? Finds the rule behind the errors of many small models, by hand."""

import numpy as np


def world(x: np.ndarray) -> np.ndarray:
    """What is to be learned: a line with ever finer waves. However large a model is, there is always something more to discover."""
    return sum(np.sin(2.0**k * x + k) / 1.7**k for k in range(9))


def error(knots: int, examples: int, seed: int = 0) -> float:
    """Trains a model with this many weights (a line through `knots` movable points) on this many examples, and measures its error on new ones."""
    r, at = np.random.default_rng(seed), np.linspace(0, 6, knots)

    def table(x: np.ndarray) -> np.ndarray:
        return np.maximum(0, 1 - np.abs(x[:, None] - at) / (at[1] - at[0]))
    x = r.uniform(0, 6, examples)
    y = world(x) + r.normal(0, 0.3, examples)
    A = table(x)
    w = np.linalg.solve(A.T @ A + 0.05 * np.eye(knots), A.T @ y)
    new = np.linspace(0, 6, 1500)
    return float(((table(new) @ w - world(new)) ** 2).mean())


def average(knots: int, examples: int, times: int = 5) -> float:
    return float(np.mean([error(knots, examples, s) for s in range(times)]))


def rule(size: np.ndarray, err: np.ndarray) -> tuple[float, float]:
    """Fits error = a / size^b. If you take the logarithm of both, that is a straight line."""
    b, a = np.polyfit(np.log(size), np.log(err), 1)
    return float(np.exp(a)), float(-b)


def best_split(budget: int, shares: list[int]) -> list[tuple[int, int, float]]:
    """The budget is weights times examples, because every example has to go through all weights. Tries out several ways of dividing it."""
    return [(k, budget // k, average(k, budget // k)) for k in shares]
