"""Leaving customers with scikit-learn: chances, three possible answers, and how honest the chances are."""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler

ANSWERS = ["stays", "changes the plan", "leaves"]


def customers(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Complaints, years and the bill in euros. The answer is 0, 1 or 2: stays, changes the plan, leaves."""
    rng = np.random.default_rng(seed)
    X = np.column_stack([rng.integers(0, 7, n), rng.uniform(0, 10, n).round(1), rng.normal(40, 12, n).round()])
    scores = np.column_stack([np.zeros(n), 0.09 * (X[:, 2] - 45), 1.0 * X[:, 0] - 0.5 * X[:, 1] - 0.3])
    return X, (scores + rng.gumbel(size=(n, 3))).argmax(axis=1)


def model() -> Pipeline:
    """Bring all columns to one scale, then learn. One set of weights for each answer."""
    return make_pipeline(StandardScaler(), LogisticRegression())


def softmax(z: np.ndarray) -> np.ndarray:
    """Turns one number for each answer into chances that add up to 1."""
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


def honesty(chances: np.ndarray, truth: np.ndarray, groups: int = 5) -> list[tuple[float, float, int]]:
    """For customers with about the same chance: what was said, what happened, and how many they are."""
    out = []
    for low in np.arange(groups) / groups:
        inside = (chances >= low) & (chances < low + 1 / groups + (low == 1 - 1 / groups))
        if inside.any():
            out.append((float(chances[inside].mean()), float(truth[inside].mean()), int(inside.sum())))
    return out
