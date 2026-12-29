"""Asking a crowd of advisers: many trees, each grown from other examples, vote."""

from dataclasses import dataclass, field

import numpy as np


@dataclass
class Tree:
    """A small tree for yes or no with numbers in the columns. Each node looks only at a few columns, drawn by chance."""

    columns: int
    smallest: int
    rng: np.random.Generator
    nodes: list[tuple] = field(default_factory=list)

    def fit(self, X: np.ndarray, y: np.ndarray) -> Tree:
        self.nodes = []
        self._grow(X, y)
        return self

    def _grow(self, X: np.ndarray, y: np.ndarray) -> int:
        me = len(self.nodes)
        self.nodes.append((None, 0.0, 0, 0, y.mean()))
        if len(y) < 2 * self.smallest or y.min() == y.max():
            return me
        best = min((self._cut(X[:, c], y, c) for c in self.rng.choice(X.shape[1], self.columns, replace=False)), key=lambda t: t[0])
        if not np.isfinite(best[0]):
            return me
        _, place, column = best
        left = X[:, column] <= place
        self.nodes[me] = (column, place, self._grow(X[left], y[left]), self._grow(X[~left], y[~left]), y.mean())
        return me

    def _cut(self, values: np.ndarray, y: np.ndarray, column: int) -> tuple[float, float, int]:
        """The border that leaves both groups least mixed (Gini). O(n log n)."""
        order = np.argsort(values, kind="stable")
        v, a = values[order], y[order].astype(float)
        n, yes = np.arange(1, len(v)), np.cumsum(a)[:-1]
        m, rest = len(v) - n, a.sum() - yes
        mixed = yes * (n - yes) / n + rest * (m - rest) / m
        mixed[(v[1:] == v[:-1]) | (n < self.smallest) | (m < self.smallest)] = np.inf
        i = int(np.argmin(mixed)) if len(mixed) else 0
        return (float(mixed[i]), float((v[i] + v[i + 1]) / 2), column) if len(mixed) else (np.inf, 0.0, column)

    def chance(self, X: np.ndarray) -> np.ndarray:
        out = np.empty(len(X))
        for i, row in enumerate(X):
            node = self.nodes[0]
            while node[0] is not None:
                node = self.nodes[node[2] if row[node[0]] <= node[1] else node[3]]
            out[i] = node[4]
        return out


@dataclass
class Forest:
    """Each tree gets its own sample of the examples, drawn with putting back, and so sees about 63% of them."""

    size: int = 50
    columns: int = 2
    smallest: int = 1
    seed: int = 0
    trees: list[Tree] = field(default_factory=list)
    votes_outside: np.ndarray | None = None

    def fit(self, X: np.ndarray, y: np.ndarray) -> Forest:
        """O(size * n log n) for each level. Also collects the votes of the trees that have not seen an example."""
        rng, n = np.random.default_rng(self.seed), len(y)
        total, count, self.trees = np.zeros(n), np.zeros(n), []
        for _ in range(self.size):
            drawn = rng.integers(0, n, n)
            tree = Tree(self.columns, self.smallest, rng).fit(X[drawn], y[drawn])
            outside = np.setdiff1d(np.arange(n), drawn)
            total[outside] += tree.chance(X[outside]) > 0.5
            count[outside] += 1
            self.trees.append(tree)
        self.votes_outside = np.divide(total, count, out=np.full(n, np.nan), where=count > 0)
        return self

    def votes(self, X: np.ndarray) -> np.ndarray:
        """The share of trees that say yes."""
        return np.mean([t.chance(X) > 0.5 for t in self.trees], axis=0)

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.votes(X) > 0.5


def right(said: np.ndarray, truth: np.ndarray) -> float:
    return float(np.mean(said == truth))
