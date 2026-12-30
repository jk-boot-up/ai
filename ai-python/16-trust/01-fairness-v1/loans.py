"""A loan model that treats two groups differently, although nobody has told it to."""

import numpy as np


def people(n: int = 20_000, seed: int = 0) -> dict[str, np.ndarray]:
    """People from two parts of a town, hill and valley. Both pay back equally often. But the savings of the valley people are often
    at a small bank that sends no reports, so that on paper, they look poorer than they are."""
    rng = np.random.default_rng(seed)
    valley = rng.random(n) < 0.4
    careful = rng.normal(0, 1, n)                                          # what really counts, and what nobody can see directly
    savings = careful + rng.normal(0, 0.6, n) - 0.9 * valley
    income = careful + rng.normal(0, 1.0, n)
    street = np.where(valley, 1.0, -1.0) + rng.normal(0, 0.7, n)           # the postcode nearly gives away the group
    pays = rng.random(n) < 1 / (1 + np.exp(-(1.8 * careful + 0.4)))
    return {"valley": valley, "savings": savings, "income": income, "street": street, "pays": pays}


def old_decisions(p: dict[str, np.ndarray], seed: int = 1) -> np.ndarray:
    """What the clerks decided in the past. They looked at the savings, and trusted the valley a little less."""
    luck = np.random.default_rng(seed).normal(0, 0.5, len(p["pays"]))
    return p["savings"] + 0.6 * p["income"] - 0.5 * p["valley"] + luck > -0.2


class Clerk:
    """A small model that learns from old cases who gets a loan."""

    def __init__(self, columns: list[str]) -> None:
        self.columns = columns

    def _table(self, p: dict[str, np.ndarray]) -> np.ndarray:
        return np.column_stack([p[c].astype(float) for c in self.columns] + [np.ones(len(p["pays"]))])

    def learn(self, p: dict[str, np.ndarray], answer: np.ndarray, steps: int = 400, pace: float = 0.8) -> Clerk:
        x, self.w = self._table(p), np.zeros(len(self.columns) + 1)
        for _ in range(steps):
            self.w -= pace * x.T @ (1 / (1 + np.exp(-(x @ self.w))) - answer) / len(x)
        return self

    def points(self, p: dict[str, np.ndarray]) -> np.ndarray:
        return 1 / (1 + np.exp(-(self._table(p) @ self.w)))


def audit(yes: np.ndarray, p: dict[str, np.ndarray]) -> dict[str, dict[str, float]]:
    """For each group: how many get a loan, how many of the good payers get one, and how many loans are paid back."""
    out = {}
    for name, g in (("hill", ~p["valley"]), ("valley", p["valley"])):
        out[name] = {"yes": float(yes[g].mean()), "good": float(yes[g & p["pays"]].mean()), "back": float(p["pays"][g & yes].mean())}
    return out


def fair_limits(points: np.ndarray, p: dict[str, np.ndarray], good: float) -> np.ndarray:
    """A separate limit for each group, so that good payers have the same chance everywhere."""
    limit = np.zeros(len(points))
    for g in (~p["valley"], p["valley"]):
        limit[g] = np.quantile(points[g & p["pays"]], 1 - good)
    return points > limit


def profit(yes: np.ndarray, p: dict[str, np.ndarray], wins: float = 1, loses: float = 2) -> float:
    """What the bank earns with a hundred people: a loan that is paid back brings one, and a lost one costs two."""
    return float((wins * (yes & p["pays"]) - loses * (yes & ~p["pays"])).mean() * 100)
