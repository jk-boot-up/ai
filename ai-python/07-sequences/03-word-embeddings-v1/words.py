"""Words as points: words with the same neighbours lie close together. Counted, not learned."""

import random

import numpy as np

ANIMALS = ["dog", "cat", "horse", "cow", "rabbit"]
FOODS = ["bread", "cheese", "soup", "pizza", "rice"]
TOWNS = ["paris", "rome", "london", "berlin", "madrid"]
PEOPLE = ["king", "queen", "man", "woman", "boy", "girl"]
PATTERNS = [
    ("the {a} sleeps in the garden", 1), ("the {a} runs across the field", 1),
    ("my {a} is hungry and wants to play", 1), ("we feed the {a} every morning", 1),
    ("we eat {f} for dinner", 1), ("she cooks {f} in the kitchen", 1),
    ("fresh {f} tastes good with salt", 1), ("he buys {f} at the market", 1),
    ("we fly to {t} in summer", 1), ("the train to {t} leaves at noon", 1),
    ("the streets of {t} are full of people", 1), ("she lives in {t} near the river", 1),
    ("the king wears his golden crown in the palace", 2), ("the queen wears her golden crown in the palace", 2),
    ("the king rules his country from the palace", 2), ("the queen rules her country from the palace", 2),
    ("the man puts on his coat and goes to work", 2), ("the woman puts on her coat and goes to work", 2),
    ("the man drives his car to work", 2), ("the woman drives her car to work", 2),
    ("the boy takes his bag and goes to school", 2), ("the girl takes her bag and goes to school", 2),
    ("the boy does his homework for school", 2), ("the girl does her homework for school", 2),
]


def texts(n: int = 4000, seed: int = 0) -> list[list[str]]:
    """Simple sentences about animals, food, towns and people."""
    r = random.Random(seed)
    chosen = r.choices([p for p, _ in PATTERNS], [w for _, w in PATTERNS], k=n)
    return [p.format(a=r.choice(ANIMALS), f=r.choice(FOODS), t=r.choice(TOWNS)).split() for p in chosen]


class Words:
    """Counts the neighbours of every word, keeps what is surprising, and presses it into a few numbers."""

    def __init__(self, sentences: list[list[str]], near: int = 3, numbers: int = 12) -> None:
        self.words = sorted({w for s in sentences for w in s})
        self.place = {w: i for i, w in enumerate(self.words)}
        self.counts = np.zeros((len(self.words), len(self.words)))
        for s in sentences:
            ids = [self.place[w] for w in s]
            for i, a in enumerate(ids):
                for b in ids[max(0, i - near) : i] + ids[i + 1 : i + 1 + near]:
                    self.counts[a, b] += 1
        self.surprise = self.surprising(self.counts)
        u, s, _ = np.linalg.svd(self.surprise)
        points = u[:, :numbers] * np.sqrt(s[:numbers])
        self.points = points / (np.linalg.norm(points, axis=1, keepdims=True) + 1e-12)

    @staticmethod
    def surprising(counts: np.ndarray) -> np.ndarray:
        """How much more often do two words meet than by chance? Everything that is not more often becomes 0."""
        total = counts.sum()
        by_chance = counts.sum(axis=1, keepdims=True) * counts.sum(axis=0, keepdims=True) / total
        with np.errstate(divide="ignore"):
            return np.maximum(np.log(counts / by_chance), 0)

    def __getitem__(self, word: str) -> np.ndarray:
        return self.points[self.place[word]]

    def alike(self, a: str, b: str) -> float:
        return float(self[a] @ self[b])

    def nearest(self, point: np.ndarray, how_many: int = 4, without: tuple[str, ...] = ()) -> list[tuple[str, float]]:
        scores = self.points @ point / (np.linalg.norm(point) + 1e-12)
        order = [i for i in np.argsort(-scores) if self.words[i] not in without]
        return [(self.words[i], float(scores[i])) for i in order[:how_many]]

    def is_to(self, a: str, b: str, c: str) -> list[tuple[str, float]]:
        """a is to b as c is to what?"""
        return self.nearest(self[b] - self[a] + self[c], 3, (a, b, c))
