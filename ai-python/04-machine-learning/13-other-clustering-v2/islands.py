"""Other ways to group with scikit-learn and SciPy: HDBSCAN, family trees with different rules, and an honest comparison."""

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from sklearn.cluster import DBSCAN, HDBSCAN, KMeans
from sklearn.metrics import adjusted_rand_score


def rings(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    kind = np.arange(n) % 2
    angle, radius = rng.uniform(0, 2 * np.pi, n), np.where(kind == 0, 1.0, 2.6) + rng.normal(0, 0.1, n)
    return np.column_stack([radius * np.cos(angle), radius * np.sin(angle)]), kind


def dense_and_thin(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    kind = np.arange(n) % 3
    centre = np.array([[0.0, 0], [2.2, 0], [9, 0]])[kind]
    return centre + rng.normal(0, 1, (n, 2)) * np.array([0.25, 0.25, 1.6])[kind][:, None], kind


def round_clouds(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    kind = np.arange(n) % 3
    return np.array([[0.0, 0], [4.2, 0], [2.1, 3.6]])[kind] + rng.normal(0, 0.95, (n, 2)), kind


SHAPES = {"a ring in a ring": rings, "dense and thin": dense_and_thin, "round clouds": round_clouds}


def ways(k: int) -> dict:
    """Four ways. Only k-means and the family tree are told how many groups there are."""
    return {
        "k-means": lambda X: KMeans(k, n_init=10, random_state=0).fit_predict(X),
        "family tree": lambda X: fcluster(linkage(X, "ward"), k, "maxclust"),
        "DBSCAN": lambda X: DBSCAN(eps=0.5, min_samples=5).fit_predict(X),
        "HDBSCAN": lambda X: HDBSCAN(min_cluster_size=15, copy=True).fit_predict(X),
    }


def agreement(found: np.ndarray, truth: np.ndarray) -> float:
    """The adjusted Rand index: 1 if both groupings are the same, whatever the names, and about 0 for pure chance."""
    return float(adjusted_rand_score(truth, found))
