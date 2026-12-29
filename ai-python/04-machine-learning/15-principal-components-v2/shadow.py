"""Principal components with scikit-learn: digits as a map, as a few strokes, and without noise."""

import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline


def digits() -> tuple[np.ndarray, np.ndarray]:
    """1,797 handwritten digits, each with 64 points from 0 (white) to 16 (black)."""
    return load_digits(return_X_y=True)


def needed(X: np.ndarray, share: float) -> int:
    """How many directions show at least this share of all differences."""
    return int(PCA(share, svd_solver="full").fit(X).n_components_)


def rebuilt(X: np.ndarray, keep: int) -> np.ndarray:
    """Every digit from only `keep` numbers."""
    model = PCA(keep, random_state=0).fit(X)
    return model.inverse_transform(model.transform(X))


def reading(X: np.ndarray, y: np.ndarray, keep: int | None = None) -> float:
    """How well the digits are read, with all 64 points or only a few numbers. The shadow is learned inside each exam."""
    reader = LogisticRegression(max_iter=500)
    model = reader if keep is None else make_pipeline(PCA(keep, random_state=0), reader)
    return float(cross_val_score(model, X / 16, y, cv=5).mean())


def cleaned(X: np.ndarray, noise: float, keep: int, seed: int = 0) -> tuple[float, float]:
    """Adds noise and removes it again with the directions of clean digits. Returns how wrong the points are before and after."""
    dirty = X + np.random.default_rng(seed).normal(0, noise, X.shape)
    model = PCA(keep, random_state=0).fit(X)
    clean = model.inverse_transform(model.transform(dirty))
    return float(np.sqrt(((dirty - X) ** 2).mean())), float(np.sqrt(((clean - X) ** 2).mean()))
