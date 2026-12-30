"""Why was I turned down? Three ways of asking a model that only says a number."""

from itertools import combinations, permutations
from math import factorial

import numpy as np

COLUMNS = ["income", "savings", "debts", "years in the job"]
STEP = {"income": 100, "savings": 500, "debts": 500, "years in the job": 1}
LIMIT = 50.0


def people(n: int = 300, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return np.column_stack([rng.normal(2800, 700, n).clip(1000), rng.gamma(2, 3000, n), rng.gamma(1.5, 4000, n), rng.integers(0, 20, n)]).round()


def points(x: np.ndarray) -> np.ndarray:
    """The model of the bank. From outside, only its answer can be seen: from 0 to 100, and from 50 on, there is a loan.
    Debts are much worse if somebody has only just begun a job."""
    income, savings, debts, years = np.atleast_2d(x).T
    new = years < 2
    raw = (income - 2800) / 700 + np.minimum(savings, 10_000) / 5000 - debts / 5000 * (1 + 1.2 * new) - 0.3 * new
    return 100 / (1 + np.exp(-raw))


def without(person: np.ndarray, others: np.ndarray, known: tuple[int, ...]) -> float:
    """What would the model say if it only knew some of the columns? The others are taken from other people, and then averaged."""
    x = others.copy()
    x[:, list(known)] = person[list(known)]
    return float(points(x).mean())


def one_at_a_time(person: np.ndarray, others: np.ndarray) -> dict[str, float]:
    """Hides one column at a time. Easy, but what works together is counted twice, or not at all."""
    everything = tuple(range(len(COLUMNS)))
    full = float(points(person)[0])
    return {c: full - without(person, others, tuple(k for k in everything if k != i)) for i, c in enumerate(COLUMNS)}


def fair_shares(person: np.ndarray, others: np.ndarray) -> dict[str, float]:
    """Lets the columns come into the room in every possible order. Each one gets the average of what it changed on its arrival."""
    n = len(COLUMNS)
    value = {k: without(person, others, k) for r in range(n + 1) for k in combinations(range(n), r)}
    share = np.zeros(n)
    for order in permutations(range(n)):
        for i, c in enumerate(order):
            share[c] += value[tuple(sorted(order[: i + 1]))] - value[tuple(sorted(order[:i]))]
    return dict(zip(COLUMNS, (share / factorial(n)).tolist(), strict=True))


def what_would_help(person: np.ndarray, column: str, up: bool, most: int = 200) -> float | None:
    """The smallest change of one column with which the answer becomes a yes."""
    i, x = COLUMNS.index(column), person.astype(float).copy()
    for _ in range(most):
        x[i] = max(0, x[i] + (1 if up else -1) * STEP[column])
        if points(x)[0] >= LIMIT:
            return float(x[i])
        if x[i] == 0 and not up:
            return None
    return None


def for_everybody(group: np.ndarray, others: np.ndarray) -> dict[str, float]:
    """How much does each column move the answer, on average over many people, no matter in which direction?"""
    all_ = [fair_shares(p, others) for p in group]
    return {c: float(np.mean([abs(a[c]) for a in all_])) for c in COLUMNS}
