"""Decision trees with scikit-learn: questions about numbers, cutting back, and reading the tree."""

import numpy as np
from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeClassifier, export_text

COLUMNS = ["temperature", "wind", "rain"]


def days(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Temperature in degrees, wind in km/h, rain in mm. They play when it is dry, not too windy and not too cold or hot; one day in ten is a surprise."""
    rng = np.random.default_rng(seed)
    X = np.column_stack([rng.normal(18, 8, n), rng.gamma(3, 6, n), np.maximum(0, rng.normal(0, 3, n))]).round(1)
    good = (X[:, 0] > 12) & (X[:, 0] < 30) & (X[:, 1] < 25) & (X[:, 2] < 1)
    return X, good ^ (rng.random(n) < 0.1)


def cut_back(X: np.ndarray, y: np.ndarray) -> GridSearchCV:
    """Grows a full tree, and tries different prices for each leaf (cost-complexity pruning) with five exams."""
    prices = np.unique(DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(X, y).ccp_alphas.clip(0))
    chosen = prices[np.linspace(0, len(prices) - 2, min(30, len(prices) - 1)).astype(int)]
    return GridSearchCV(DecisionTreeClassifier(random_state=0), {"ccp_alpha": chosen}, cv=5).fit(X, y)


def as_text(tree: DecisionTreeClassifier) -> list[str]:
    return export_text(tree, feature_names=COLUMNS, decimals=1).replace("|---", "-").replace("|  ", " ").splitlines()


def best_cut(values: np.ndarray, answers: np.ndarray) -> tuple[float, float]:
    """The best place to cut one column, with the Gini measure, in one pass over the sorted values. O(n log n)."""
    order = np.argsort(values, kind="stable")
    v, a = values[order], answers[order].astype(float)
    n, left = np.arange(1, len(v)), np.cumsum(a)[:-1]
    right, m = a.sum() - left, len(v) - n
    mixed = (2 * left * (n - left) / n + 2 * right * (m - right) / m) / len(v)
    mixed[v[1:] == v[:-1]] = np.inf
    i = int(np.argmin(mixed))
    return float((v[i] + v[i + 1]) / 2), float(mixed[i])
