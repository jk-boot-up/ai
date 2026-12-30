"""Recommending films: people with the same taste, and hidden tastes that explain all stars."""

from dataclasses import dataclass

import numpy as np

UNKNOWN = np.nan


def similar(a: np.ndarray, b: np.ndarray) -> float:
    """How alike two people judge the films that both have seen: 1 the same taste, -1 the opposite. Stars are compared with each one's own average."""
    both = ~np.isnan(a) & ~np.isnan(b)
    if both.sum() < 2:
        return 0.0
    x, y = a[both] - np.nanmean(a), b[both] - np.nanmean(b)
    size = np.linalg.norm(x) * np.linalg.norm(y)
    return float(x @ y / size) if size else 0.0


def by_friends(R: np.ndarray, person: int, film: int) -> float:
    """The own average, moved by what people with a similar taste thought of the film. O(people * films)."""
    others = [(similar(R[person], R[q]), R[q, film] - np.nanmean(R[q])) for q in range(len(R)) if q != person and not np.isnan(R[q, film])]
    weight = sum(abs(w) for w, _ in others)
    moved = sum(w * d for w, d in others) / weight if weight else 0
    return float(np.clip(np.nanmean(R[person]) + moved, 1, 5))


@dataclass
class Tastes:
    """Every person and every film gets a few hidden numbers. How well they match gives the stars (matrix factorisation)."""

    size: int = 2
    price: float = 0.05
    seed: int = 0

    def fit(self, R: np.ndarray, rounds: int = 60) -> Tastes:
        """Takes turns: with fixed films, find the best person; with fixed people, find the best film. O(rounds * known stars * size²)."""
        rng = np.random.default_rng(self.seed)
        self.average = float(np.nanmean(R))
        self.people = rng.normal(0, 0.1, (R.shape[0], self.size + 2))
        self.films = rng.normal(0, 0.1, (R.shape[1], self.size + 2))
        self.people[:, 0], self.films[:, 1] = 1, 1          # so that each film and each person also has a plain "usually better or worse"
        Z = R - self.average
        for _ in range(rounds):
            self._best(self.people, self.films, Z, fixed=0)
            self._best(self.films, self.people, Z.T, fixed=1)
        return self

    def _best(self, mine: np.ndarray, others: np.ndarray, Z: np.ndarray, fixed: int) -> None:
        free = [c for c in range(self.size + 2) if c != fixed]
        for i, row in enumerate(Z):
            known = ~np.isnan(row)
            A, b = others[known][:, free], row[known] - others[known, fixed]
            mine[i, free] = np.linalg.solve(A.T @ A + self.price * max(1, known.sum()) * np.eye(len(free)), A.T @ b)

    def stars(self) -> np.ndarray:
        return (self.average + self.people @ self.films.T).clip(1, 5)
