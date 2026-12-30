"""A fair exam for a model, by hand: what counts as right, how much is luck, and who is really better."""

import re

import numpy as np

SMALL_WORDS = {"the", "a", "an", "it", "is", "of", "answer"}


def tidy(answer: str) -> str:
    """Capital letters, signs and small words do not matter."""
    return " ".join(w for w in re.findall(r"[a-z0-9]+", answer.lower()) if w not in SMALL_WORDS)


def exact(answer: str, right: str) -> bool:
    return answer == right


def fair(answer: str, right: list[str]) -> bool:
    """Right, if it is one of the accepted answers after tidying up."""
    return tidy(answer) in {tidy(r) for r in right}


def overlap(answer: str, right: str) -> float:
    """For long answers: how many words do both have in common? (F1)"""
    a, b = tidy(answer).split(), tidy(right).split()
    both = sum(min(a.count(w), b.count(w)) for w in set(a))
    return 2 * both / (len(a) + len(b)) if both else 0.0


def without_luck(share: float, choices: int) -> float:
    """0 for pure guessing, and 1 for everything right."""
    return (share - 1 / choices) / (1 - 1 / choices)


def span(right: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Between which two values does the real ability lie, with 95% certainty? (Wilson)"""
    p = right / n
    middle, wide = p + z * z / (2 * n), z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (middle - wide) / (1 + z * z / n), (middle + wide) / (1 + z * z / n)


def really_better(a: np.ndarray, b: np.ndarray, times: int = 5000, seed: int = 0) -> float:
    """Both had the same questions. How often would b win, if the questions had been drawn differently?"""
    i = np.random.default_rng(seed).integers(0, len(a), (times, len(a)))
    d = b.astype(float) - a
    return float((d[i].sum(1) > 0).mean())


def ladder(games: list[tuple[str, str]], rounds: int = 200) -> dict[str, float]:
    """People compare two answers each time (winner, loser). Finds points for all, so that the results become as likely as possible. The average is 1000."""
    names = sorted({n for g in games for n in g})
    at = {n: i for i, n in enumerate(names)}
    won = np.zeros((len(names), len(names)))
    for w, lost in games:
        won[at[w], at[lost]] += 1
    played, s = won + won.T, np.ones(len(names))
    for _ in range(rounds):                              # Bradley and Terry
        s = (won.sum(1) + 0.1) / ((played / (s[:, None] + s)).sum(1) + 0.1 / s.mean())
        s /= np.exp(np.log(s).mean())
    return {n: float(1000 + 400 * np.log10(s[i])) for n, i in at.items()}


def arena(strength: dict[str, float], n: int, first_bonus: float = 0.0, seed: int = 0) -> list[tuple[str, str]]:
    """Plays games between models whose real strength we know. With `first_bonus`, the judge likes what comes first."""
    r, names, out = np.random.default_rng(seed), list(strength), []
    for _ in range(n):
        a, b = r.choice(names, 2, replace=False)
        p = 1 / (1 + 10 ** ((strength[b] - strength[a] - first_bonus) / 400))
        out.append((str(a), str(b)) if r.random() < p else (str(b), str(a)))
    return out


def answers(ability: float, difficulty: np.ndarray, seed: int, known: np.ndarray | None = None) -> np.ndarray:
    """A made-up model takes the exam. Questions that it already `known` from its training are always right."""
    got = np.random.default_rng(seed).random(len(difficulty)) < 1 / (1 + np.exp(difficulty - ability))
    return got | known if known is not None else got
