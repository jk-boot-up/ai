"""Random forests with scikit-learn, on real measurements, with an honest look at what matters."""

import numpy as np
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier


def wines() -> tuple[np.ndarray, np.ndarray, list[str]]:
    """178 Italian wines from three growers, with 13 chemical measurements each. The data come with the library."""
    data = load_wine()
    return data.data, data.target, list(data.feature_names)


def forest(trees: int = 100, seed: int = 0, **options) -> RandomForestClassifier:
    return RandomForestClassifier(trees, random_state=seed, **options)


def spread(model_of_seed, X: np.ndarray, y: np.ndarray, seeds: int = 3) -> tuple[float, float, float]:
    """The average, the worst and the best mark when only the random numbers change."""
    marks = [cross_val_score(model_of_seed(s), X, y, cv=5).mean() for s in range(seeds)]
    return float(np.mean(marks)), float(min(marks)), float(max(marks))


def tree(seed: int = 0) -> DecisionTreeClassifier:
    return DecisionTreeClassifier(random_state=seed)


def importance(model: RandomForestClassifier, X: np.ndarray, y: np.ndarray, names: list[str], n: int = 4) -> list[tuple[str, float]]:
    """Mixes up one column after the other, and sees how much worse the forest gets. Use examples that it has not learned from."""
    result = permutation_importance(model, X, y, n_repeats=10, random_state=0)
    order = np.argsort(-result.importances_mean)[:n]
    return [(names[i], float(result.importances_mean[i])) for i in order]


def with_noise(X: np.ndarray, seed: int = 0) -> np.ndarray:
    """Adds one column with a different random number in every row, and one with only yes or no."""
    rng = np.random.default_rng(seed)
    return np.column_stack([X, rng.random(len(X)), rng.integers(0, 2, len(X))])
