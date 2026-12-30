"""Choosing with scikit-learn: grid, random search and successive halving, and an exam around the search."""

import numpy as np
from scipy.stats import loguniform
from sklearn.base import clone
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.experimental import enable_halving_search_cv  # noqa: F401
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, HalvingRandomSearchCV, RandomizedSearchCV, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


def guests(n: int = 600, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Will the guest come back? Twelve facts about the evening, of which six matter, and some moods."""
    X, y = make_classification(n, 12, n_informative=6, n_redundant=2, n_clusters_per_class=3, flip_y=0.08, class_sep=0.9, random_state=0)
    order = np.random.default_rng(seed).permutation(n)
    return X[order], y[order]


def candidates() -> dict:
    """Four quite different models."""
    return {
        "logistic regression": make_pipeline(StandardScaler(), LogisticRegression()),
        "nearest neighbours": make_pipeline(StandardScaler(), KNeighborsClassifier(9)),
        "forest": RandomForestClassifier(100, random_state=0),
        "support vectors": make_pipeline(StandardScaler(), SVC()),
    }


def marks(model, X: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """The average of ten exams, and how much they vary."""
    m = cross_val_score(model, X, y, cv=10)
    return float(m.mean()), float(m.std())


def searches(seed: int = 0) -> dict:
    """Three ways to look for good settings of the support vectors."""
    model = candidates()["support vectors"]
    free = {"svc__C": loguniform(0.01, 1000), "svc__gamma": loguniform(0.0001, 10)}
    return {
        "every corner": GridSearchCV(model, {"svc__C": np.logspace(-2, 3, 8), "svc__gamma": np.logspace(-4, 1, 8)}, cv=5),
        "random darts": RandomizedSearchCV(model, free, n_iter=20, cv=5, random_state=seed),
        "a knockout cup": HalvingRandomSearchCV(model, free, n_candidates=27, factor=3, min_resources=50, cv=5, random_state=seed),
    }


def work(search, rows: int) -> float:
    """How many full trainings the search cost, if a training with fewer rows counts less."""
    if not hasattr(search, "n_resources_"):
        return len(search.cv_results_["params"])
    return sum(n * r for n, r in zip(search.n_candidates_, search.n_resources_, strict=True)) / rows


def around(search, X: np.ndarray, y: np.ndarray) -> float:
    """The exam around the whole search."""
    return float(cross_val_score(clone(search), X, y, cv=5).mean())

