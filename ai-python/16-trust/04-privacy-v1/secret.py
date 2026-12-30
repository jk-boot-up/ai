"""Learning from data without giving it away: noise, coins, and models that travel in place of the data."""

import numpy as np


def village(n: int = 2000, seed: int = 0) -> dict[str, np.ndarray]:
    """What a doctor knows about the people of a small town."""
    rng = np.random.default_rng(seed)
    return {"postcode": rng.integers(0, 12, n), "born": rng.integers(1935, 2008, n), "woman": rng.integers(0, 2, n), "ill": rng.random(n) < 0.12}


def unique(v: dict[str, np.ndarray], columns: list[str]) -> float:
    """How many people can be told apart by these columns alone, although no name is given?"""
    _, which, count = np.unique(np.column_stack([v[c] for c in columns]), axis=0, return_inverse=True, return_counts=True)
    return float((count[which.ravel()] == 1).mean())


def coarse(v: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Rougher data: only the decade of birth, and larger districts."""
    return {**v, "born": v["born"] // 10, "postcode": v["postcode"] // 4}


def with_noise(true: float, privacy: float, rng: np.random.Generator, reach: float = 1) -> float:
    """Adds chance to a count. One person can change it by `reach` at most, and the noise is just large enough to hide that."""
    return true + rng.laplace(0, reach / privacy)


def guess_secret(privacy: float | None, times: int = 4000, seed: int = 0) -> float:
    """A spy knows everybody except Ben, and sees the count of the ill. How often do they guess right whether he is ill?"""
    rng = np.random.default_rng(seed)
    ben, others, right = rng.integers(0, 2, times), 240, 0
    for b in ben:
        seen = others + b if privacy is None else with_noise(others + b, privacy, rng)
        right += (seen > others + 0.5) == b
    return right / times


def off(privacy: float, true: int, times: int = 4000, seed: int = 0) -> float:
    """By how much is the published number wrong, on average?"""
    rng = np.random.default_rng(seed)
    return float(np.mean([abs(with_noise(true, privacy, rng) - true) for _ in range(times)]))


def with_a_coin(truth: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Toss a coin. Heads: tell the truth. Tails: toss again, and say yes or no by that."""
    heads = rng.random(len(truth)) < 0.5
    return np.where(heads, truth, rng.random(len(truth)) < 0.5)


def from_coins(answers: np.ndarray) -> float:
    """A quarter of all the answers is a yes from the second coin. Take it away, and double the rest."""
    return float(2 * (answers.mean() - 0.25))


def hospital(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Each hospital has its own patients: ten measured values, and whether a treatment worked."""
    rng, way = np.random.default_rng(seed), np.random.default_rng(99).normal(0, 1, 10)
    x = rng.normal(0, 1, (n, 10)) + rng.normal(0, 0.5, 10)
    return x, (rng.random(n) < 1 / (1 + np.exp(-x @ way))).astype(float)


def practise(w: np.ndarray, x: np.ndarray, y: np.ndarray, steps: int = 20, pace: float = 0.3) -> np.ndarray:
    for _ in range(steps):
        w = w - pace * x.T @ (1 / (1 + np.exp(-x @ w)) - y) / len(y)
    return w


def travel(places: list[tuple[np.ndarray, np.ndarray]], rounds: int = 15) -> np.ndarray:
    """The model travels, and the data stay at home. Each place practises a little, and only the weights are averaged."""
    w = np.zeros(places[0][0].shape[1])
    size = np.array([len(y) for _, y in places], float)
    for _ in range(rounds):
        w = np.average([practise(w, x, y) for x, y in places], axis=0, weights=size)
    return w


def right(w: np.ndarray, x: np.ndarray, y: np.ndarray) -> float:
    return float(((x @ w > 0) == (y > 0.5)).mean())
