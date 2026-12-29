"""Support vector machines with scikit-learn: bent streets with the kernel trick, and the search for good settings."""

import numpy as np
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


def moons(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Two villages along a bent river: two half moons that reach into each other."""
    rng = np.random.default_rng(seed)
    y = np.arange(n) % 2
    t = rng.uniform(0, np.pi, n)
    X = np.where(y[:, None] == 0, np.column_stack([np.cos(t), np.sin(t)]), np.column_stack([1 - np.cos(t), 0.4 - np.sin(t)]))
    return X + rng.normal(0, 0.2, (n, 2)), y


def nearness(a: np.ndarray, b: np.ndarray, gamma: float) -> np.ndarray:
    """The RBF kernel: 1 for the same place, and quickly towards 0 with the distance. A large gamma only sees the closest houses."""
    return np.exp(-gamma * ((a[:, None, :] - b[None]) ** 2).sum(axis=2))


def by_hand(model: SVC, X: np.ndarray) -> np.ndarray:
    """What the model computes: how near the new place is to each house at the edge, weighted and added up."""
    return nearness(X, model.support_vectors_, model._gamma) @ model.dual_coef_[0] + model.intercept_[0]


def search(X: np.ndarray, y: np.ndarray) -> GridSearchCV:
    """Tries prices and gammas in steps of ten, with five exams each."""
    model = make_pipeline(StandardScaler(), SVC())
    return GridSearchCV(model, {"svc__C": [0.1, 1, 10, 100], "svc__gamma": [0.01, 0.1, 1, 10, 100]}, cv=5).fit(X, y)
