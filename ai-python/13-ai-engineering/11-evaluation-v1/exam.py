"""Knowing whether a change made it better: an exam, a look at luck, and an examiner."""

import re

import numpy as np

SUBJECTS = ["bills", "delivery", "returns", "account"]
OLD = {"bills": 0.60, "delivery": 0.68, "returns": 0.80, "account": 0.70}       # how often each version is really right, if one could ask for ever
NEW = {"bills": 0.82, "delivery": 0.80, "returns": 0.62, "account": 0.82}


def sit(skill: dict[str, float], n: int, seed: int = 0, version: int = 0) -> np.ndarray:
    """One version sits an exam with n questions. Some questions are hard for everybody: that part is the same for both versions."""
    hard = np.random.default_rng(seed).random(n)
    own = np.random.default_rng([seed, version + 1]).random(n)
    which = np.array([skill[SUBJECTS[i % len(SUBJECTS)]] for i in range(n)])
    return np.where(np.arange(n) % 5 < 3, hard, own) < which


def misled(n: int, times: int = 2000) -> float:
    """How often does the new version, which really is better, not come out ahead in an exam with n questions?"""
    return float(np.mean([sit(NEW, n, s, 1).sum() <= sit(OLD, n, s, 0).sum() for s in range(times)]))


def only_one(a: np.ndarray, b: np.ndarray) -> tuple[int, int]:
    """Questions that only the old one got right, and those that only the new one did. The others say nothing about the difference."""
    return int((a & ~b).sum()), int((b & ~a).sum())


def luck(a: np.ndarray, b: np.ndarray, times: int = 10_000, seed: int = 0) -> float:
    """If both were equally good, how often would a coin make a difference as large as this one?"""
    lost, won = only_one(a, b)
    heads = np.random.default_rng(seed).binomial(lost + won, 0.5, times)
    return float((np.abs(2 * heads - lost - won) >= abs(won - lost)).mean())


def between(a: np.ndarray, b: np.ndarray, times: int = 5000, seed: int = 0) -> tuple[float, float]:
    """Draws the exam again and again from its own questions. Where do 95 of 100 differences lie?"""
    d = b.astype(float) - a
    rng = np.random.default_rng(seed)
    low, high = np.quantile(d[rng.integers(len(d), size=(times, len(d)))].mean(1), [0.025, 0.975])
    return float(low), float(high)


def by_subject(right: np.ndarray) -> dict[str, float]:
    return {s: float(right[i::len(SUBJECTS)].mean()) for i, s in enumerate(SUBJECTS)}


def best_of(tries: int, n: int = 200, seed: int = 0) -> tuple[float, float]:
    """Many changes that change nothing at all. The best one looks good in the exam. And in a fresh exam?"""
    rng = np.random.default_rng(seed)
    first, fresh = (rng.random((tries, n)) < 0.7).mean(1), (rng.random((tries, n)) < 0.7).mean(1)
    return float(first.max()), float(fresh[first.argmax()])


ANSWERS = [     # what should come out, what was answered, and what a person says about it
    ("14 days", "14 days", True), ("14 days", "You have 14 days to send it back.", True), ("14 days", "You have fourteen days.", True),
    ("14 days", "It is not 14 days, but 30.", False), ("14 days", "30 days", False), ("4.90 euros", "Delivery costs 4.90 Euros.", True),
    ("4.90 euros", "4.9 euros", True), ("4.90 euros", "14.90 euros", False), ("yes", "Yes, you can.", True), ("yes", "No.", False),
    ("yes", "Yesterday was a holiday.", False), ("by letter", "By letter, please.", True),
]
NUMBERS = {"fourteen": "14", "thirty": "30", "two": "2"}


def exactly(want: str, got: str) -> bool:
    return want == got


def contains(want: str, got: str) -> bool:
    return want.lower() in got.lower()


def careful(want: str, got: str) -> bool:
    """Compares whole words, reads numbers as numbers, and watches out for a not."""
    def clean(t: str) -> list[str]:
        out = [NUMBERS.get(w, w) for w in re.findall(r"\d+(?:\.\d+)?|[a-z]+", t.lower())]
        return [f"{float(w):g}" if w[0].isdigit() else w for w in out]
    a, b = clean(want), clean(got)
    return any(b[i:i + len(a)] == a and "not" not in b[max(0, i - 2):i] for i in range(len(b)))


def agrees(examiner) -> int:
    """How often does the examiner say the same as a person?"""
    return sum(examiner(want, got) == person for want, got, person in ANSWERS)
