"""Noticing that the world has changed: a guard next to a model that still thinks it is last year."""

import numpy as np

NAMES = ["price", "age", "size"]


def week(w: int, n: int = 500, seed: int = 0, younger: int = 20, different: int = 30) -> tuple[np.ndarray, np.ndarray]:
    """Orders of a shoe shop in one week, and which of them were sent back. From one week on, the customers are younger.
    From another one on, the same people behave differently: suddenly, even cheap shoes are sent back."""
    rng = np.random.default_rng([seed, w])
    x = rng.normal(0, 1, (n, 3))
    if w >= younger:
        x[:, 1] -= 1.2
    pull = 1.4 * x[:, 0] - 0.5 * x[:, 1] - 0.8 if w < different else -1.0 * x[:, 0] - 0.5 * x[:, 1] - 0.8
    return x, (rng.random(n) < 1 / (1 + np.exp(-pull))).astype(float)


class Model:
    """A small model that guesses which parcels come back."""

    def learn(self, x: np.ndarray, y: np.ndarray, steps: int = 800, pace: float = 0.5) -> Model:
        self.w, self.b = np.zeros(x.shape[1]), 0.0
        for _ in range(steps):
            off = self.guess(x) - y
            self.w -= pace * x.T @ off / len(y)
            self.b -= pace * off.mean()
        return self

    def guess(self, x: np.ndarray) -> np.ndarray:
        return 1 / (1 + np.exp(-(x @ self.w + self.b)))

    def right(self, x: np.ndarray, y: np.ndarray) -> float:
        return float(((self.guess(x) > 0.5) == (y > 0.5)).mean())


def shift(before: np.ndarray, now: np.ndarray, boxes: int = 10) -> float:
    """How different are two lots of numbers? Both are put into ten boxes that used to be equally full. Zero means: nothing has changed."""
    edges = np.quantile(before, np.linspace(0, 1, boxes + 1)[1:-1])
    a = (np.bincount(np.searchsorted(edges, before), minlength=boxes) + 0.5) / (len(before) + boxes / 2)
    b = (np.bincount(np.searchsorted(edges, now), minlength=boxes) + 0.5) / (len(now) + boxes / 2)
    return float(((b - a) * np.log(b / a)).sum())


class Guard:
    """Compares each week with the time in which the model has learned. It needs no right answers for that."""

    def __init__(self, x: np.ndarray, limit: float = 0.2) -> None:
        self.x, self.limit = x, limit

    def look(self, now: np.ndarray) -> dict[str, float]:
        return {name: shift(self.x[:, i], now[:, i]) for i, name in enumerate(NAMES)}

    def alarm(self, now: np.ndarray) -> list[str]:
        return [name for name, s in self.look(now).items() if s > self.limit]


def false_alarms(guard: Guard, n: int, weeks: int = 200) -> float:
    """Quiet weeks with only n orders each: how often does the guard shout although nothing has happened?"""
    return sum(bool(guard.alarm(week(0, n, seed=s + 1)[0])) for s in range(weeks)) / weeks
