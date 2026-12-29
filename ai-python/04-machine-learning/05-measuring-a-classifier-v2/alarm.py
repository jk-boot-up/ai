"""Measuring with scikit-learn: tables for several answers, rare cases, and a limit chosen on separate data."""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, confusion_matrix, precision_recall_curve, roc_auc_score

KINDS = ["quiet", "toast", "fire"]


def nights(n: int, seed: int, fire: float = 0.02) -> tuple[np.ndarray, np.ndarray]:
    """Smoke and heat of n nights, and what it was: 0 quiet, 1 burnt toast, 2 a fire."""
    rng = np.random.default_rng(seed)
    kind = rng.choice(3, n, p=[0.9 - fire, 0.1, fire])
    middle = np.array([[2, 20], [6, 24], [7, 38]])[kind]
    return middle + rng.normal(0, [1.3, 6], (n, 2)), kind


def table(truth: np.ndarray, said: np.ndarray) -> np.ndarray:
    """Rows are what it was, columns are what the model said."""
    return confusion_matrix(truth, said, labels=range(len(KINDS)))


def limit_for(chances: np.ndarray, truth: np.ndarray, recall: float) -> float:
    """The highest limit that still finds this share of the fires."""
    _, found, limits = precision_recall_curve(truth, chances)
    return float(limits[np.flatnonzero(found[:-1] >= recall)[-1]])


def summary(chances: np.ndarray, truth: np.ndarray) -> tuple[float, float]:
    """The area under both curves: fires found against false alarms, and precision against recall."""
    return float(roc_auc_score(truth, chances)), float(average_precision_score(truth, chances))


def model(balanced: bool = False) -> LogisticRegression:
    """With `balanced`, a rare fire counts as much as all the quiet nights together."""
    return LogisticRegression(class_weight="balanced" if balanced else None, max_iter=1000)
