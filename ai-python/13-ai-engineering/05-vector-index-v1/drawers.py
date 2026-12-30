"""Finding the nearest among a million, by opening only a few drawers."""

import numpy as np


def many(n: int, kinds: int = 3000, size: int = 32, spread: float = 0.6, seed: int = 0, world: int = 0) -> np.ndarray:
    """Places on a map, as a model would give them: in crowds, not evenly spread. The same `world` has the same crowds."""
    centres = np.random.default_rng(world).normal(size=(kinds, size)).astype(np.float32)
    rng = np.random.default_rng(seed + 1000)
    x = centres[rng.integers(kinds, size=n)]
    x += spread * rng.standard_normal((n, size), dtype=np.float32)
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    return x


def look_at_all(x: np.ndarray, question: np.ndarray, best: int = 10) -> np.ndarray:
    """The honest way: compare the question with every single one."""
    near = x @ question
    top = np.argpartition(-near, best)[:best]
    return top[np.argsort(-near[top], kind="stable")]


def nearest(x: np.ndarray, centres: np.ndarray, at_once: int = 50_000) -> np.ndarray:
    """The nearest centre for each, in portions, so that the memory is enough."""
    return np.concatenate([(x[i:i + at_once] @ centres.T).argmax(1) for i in range(0, len(x), at_once)])


class Drawers:
    """Sorts everything into drawers once. After that, a question opens only the nearest ones."""

    def __init__(self, x: np.ndarray, drawers: int = 1000, sample: int = 30_000, rounds: int = 8, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        few = x[rng.choice(len(x), min(sample, len(x)), replace=False)]           # a sample is enough to find good drawers
        self.centres = few[rng.choice(len(few), drawers, replace=False)].copy()
        for _ in range(rounds):
            mine = nearest(few, self.centres)
            for d in range(drawers):
                if (there := few[mine == d]).size:
                    self.centres[d] = there.mean(0) / np.linalg.norm(there.mean(0))
        self.x = x
        self._sort(nearest(x, self.centres))

    def _sort(self, mine: np.ndarray) -> None:
        self.mine, self.order = mine, np.argsort(mine, kind="stable")
        self.start = np.searchsorted(mine[self.order], np.arange(len(self.centres) + 1))

    def sizes(self) -> np.ndarray:
        return np.diff(self.start)

    def search(self, question: np.ndarray, open_: int = 8, best: int = 10) -> tuple[np.ndarray, int]:
        """Opens the nearest drawers only. Also says how many places it has looked at."""
        which = np.argsort(-(self.centres @ question), kind="stable")[:open_]
        inside = np.concatenate([self.order[self.start[d]:self.start[d + 1]] for d in which])
        near = self.x[inside] @ question
        return inside[np.argsort(-near, kind="stable")[:best]], len(inside) + len(self.centres)

    def add(self, more: np.ndarray) -> None:
        """New ones go into the nearest drawer. The drawers themselves stay as they are."""
        self.x = np.concatenate([self.x, more])
        self._sort(np.concatenate([self.mine, nearest(more, self.centres)]))


def compare(index: Drawers, questions: np.ndarray, truth: list[np.ndarray], open_: int) -> tuple[float, float]:
    """How many of the ten true neighbours were found, and what share of everything was looked at."""
    found, looked = 0, 0
    for q, t in zip(questions, truth, strict=True):
        got, n = index.search(q, open_, len(t))
        found += len(set(got.tolist()) & set(t.tolist()))
        looked += n
    return found / sum(map(len, truth)), looked / len(questions) / len(index.x)
