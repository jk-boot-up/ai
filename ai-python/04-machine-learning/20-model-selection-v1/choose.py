"""Choosing fairly between many models: folds by hand, an exam inside the exam, and is the winner really better?"""

from collections.abc import Callable

import numpy as np

Model = Callable[[np.ndarray, np.ndarray, np.ndarray], np.ndarray]


def folds(n: int, k: int, rng: np.random.Generator) -> list[np.ndarray]:
    """Deals the examples into k piles, like cards. O(n)."""
    return [np.sort(pile) for pile in np.array_split(rng.permutation(n), k)]


def exams(model: Model, X: np.ndarray, y: np.ndarray, piles: list[np.ndarray]) -> np.ndarray:
    """Every pile is the exam once, and the others are for learning. Returns one mark for each pile. O(k * one learning)."""
    marks = []
    for pile in piles:
        learn = np.setdiff1d(np.arange(len(y)), pile)
        marks.append(np.mean(model(X[learn], y[learn], X[pile]) == y[pile]))
    return np.array(marks)


def choose(models: dict[str, Model], X: np.ndarray, y: np.ndarray, k: int, rng: np.random.Generator) -> tuple[str, float]:
    """The model with the best average mark, and this mark. It flatters: the winner was also lucky."""
    piles = folds(len(y), k, rng)
    marks = {name: exams(m, X, y, piles).mean() for name, m in models.items()}
    best = max(marks, key=marks.get)
    return best, float(marks[best])


def honest(models: dict[str, Model], X: np.ndarray, y: np.ndarray, k: int, rng: np.random.Generator) -> float:
    """An exam around the whole choice: choose with the learning piles only, then test the winner on a pile that had no say. O(k² * models)."""
    marks = []
    for pile in folds(len(y), k, rng):
        learn = np.setdiff1d(np.arange(len(y)), pile)
        name, _ = choose(models, X[learn], y[learn], k, rng)
        marks.append(np.mean(models[name](X[learn], y[learn], X[pile]) == y[pile]))
    return float(np.mean(marks))


def by_chance(a: np.ndarray, b: np.ndarray, rng: np.random.Generator, tries: int = 10_000) -> float:
    """a and b say for each question whether each model was right. Swaps the two at random: how often is the difference at least as large by pure luck?"""
    d = a.astype(float) - b.astype(float)
    real = abs(d.mean())
    signs = rng.choice([-1, 1], (tries, len(d)))
    return float(np.mean(np.abs((signs * d).mean(axis=1)) >= real - 1e-12))


def neighbours(k: int) -> Model:
    """k nearest neighbours in a few lines."""
    def model(X: np.ndarray, y: np.ndarray, new: np.ndarray) -> np.ndarray:
        near = np.argsort(((new[:, None] - X[None]) ** 2).sum(axis=2), axis=1, kind="stable")[:, :k]
        return y[near].mean(axis=1) > 0.5
    return model


def dice(seed: int) -> Model:
    """A model that rolls a die for every answer. It cannot be better than chance."""
    def model(_X: np.ndarray, _y: np.ndarray, new: np.ndarray) -> np.ndarray:
        rng = np.random.default_rng(abs(hash((seed, round(float(new.sum()) * 1e6)))))
        return rng.random(len(new)) < 0.5
    return model
