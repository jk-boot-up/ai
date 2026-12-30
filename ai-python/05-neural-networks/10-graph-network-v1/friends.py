"""A graph network by hand: everybody listens to their friends, and then learns from what was heard."""

from dataclasses import dataclass, field

import numpy as np

INTERESTS = ("music", "sport", "books")


def school(n: int = 150, near: float = 0.08, far: float = 0.008, noise: float = 2.0, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Pupils with an interest, friendships (mostly between pupils with the same one), and six vague hints about each of them."""
    rng = np.random.default_rng(seed)
    y = np.arange(n) % 3
    chance = np.where(y[:, None] == y[None], near, far)
    A = np.triu(rng.random((n, n)) < chance, 1)
    hints = np.eye(3)[y] @ rng.normal(0, 1, (3, 6)) + rng.normal(0, noise, (n, 6))
    return (A | A.T).astype(float), hints, y


def listening(A: np.ndarray) -> np.ndarray:
    """Who listens to whom, and how much. Everybody hears themselves, too, and people with many friends count less for each of them."""
    A = A + np.eye(len(A))
    d = 1 / np.sqrt(A.sum(axis=1))
    return A * d[:, None] * d[None]


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


@dataclass
class GraphNet:
    """Listen, weigh, bend, listen again, weigh. With S = the unit table, nobody listens, and it is an ordinary network."""

    S: np.ndarray
    hidden: int = 16
    seed: int = 0
    W: list[np.ndarray] = field(default_factory=list)

    def forward(self, X: np.ndarray) -> np.ndarray:
        self.heard = self.S @ X
        self.H = np.maximum(self.heard @ self.W[0], 0)
        self.again = self.S @ self.H
        return softmax(self.again @ self.W[1])

    def slopes(self, X: np.ndarray, y: np.ndarray, known: np.ndarray) -> list[np.ndarray]:
        """Blame comes only from pupils whose interest is known. But it walks back along the friendships, and so everybody helps."""
        blame = self.forward(X) - np.eye(3)[y]
        blame[~known] = 0
        blame /= known.sum()
        back = (self.S.T @ (blame @ self.W[1].T)) * (self.H > 0)
        return [self.heard.T @ back, self.again.T @ blame]

    def fit(self, X: np.ndarray, y: np.ndarray, known: np.ndarray, rounds: int = 200, rate: float = 0.3, small: float = 0.005) -> GraphNet:
        rng = np.random.default_rng(self.seed)
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in ((X.shape[1], self.hidden), (self.hidden, 3))]
        for _ in range(rounds):
            for w, s in zip(self.W, self.slopes(X, y, known), strict=True):
                w -= rate * (s + small * w)
        return self


def ask_a_few(y: np.ndarray, each: int = 4, seed: int = 0) -> np.ndarray:
    """Asks a few pupils of each kind about their interest."""
    rng = np.random.default_rng(seed)
    known = np.zeros(len(y), bool)
    for k in range(3):
        known[rng.choice(np.flatnonzero(y == k), each, replace=False)] = True
    return known


def spread(X: np.ndarray, S: np.ndarray, times: int) -> float:
    """How different the pupils still are from each other after listening several times, compared with before."""
    def different(Z: np.ndarray) -> float:
        Z = Z / (np.linalg.norm(Z, axis=1, keepdims=True) + 1e-12)
        return float(1 - (Z @ Z.T).mean())
    Z = X
    for _ in range(times):
        Z = S @ Z
    return different(Z) / different(X)
