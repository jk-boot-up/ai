"""The same exam with scikit-learn: split, fit, predict, score, and five exams in place of one."""

import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier


def pick_apples(n: int, seed: int, surprise: float = 0.1) -> tuple[np.ndarray, np.ndarray]:
    """X has one row for each apple (red, soft); y says whether it tasted good."""
    rng = np.random.default_rng(seed)
    X = rng.uniform(0, 10, (n, 2)).round(1)
    y = (X[:, 0] > X[:, 1] + 1) ^ (rng.random(n) < surprise)
    return X, y


def learners() -> dict:
    """Three models. Every model of the library has the same two methods: fit and predict."""
    return {"always the same": DummyClassifier(), "by heart": KNeighborsClassifier(n_neighbors=1), "a straight line": LogisticRegression()}


def marks(X: np.ndarray, y: np.ndarray, seed: int = 0) -> dict[str, tuple[float, float]]:
    """For each model, the mark on what it has learned from, and on new apples."""
    X_train, X_new, y_train, y_new = train_test_split(X, y, test_size=0.25, random_state=seed, stratify=y)
    out = {}
    for name, model in learners().items():
        model.fit(X_train, y_train)
        out[name] = (float(model.score(X_train, y_train)), float(model.score(X_new, y_new)))
    return out


def five_exams(model, X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Cross-validation: five piles, and each of them is the exam once."""
    return cross_val_score(model, X, y, cv=5)
