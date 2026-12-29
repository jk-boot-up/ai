"""Mixture models with scikit-learn: slanted clouds, the right number of them, and values that fit nowhere."""

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.mixture import GaussianMixture


def geyser(seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Eruptions of a made-up geyser: minutes that it lasts, and minutes until the next one. Two kinds; the second list says which."""
    rng = np.random.default_rng(seed)
    long = rng.random(400) < 0.62
    lasts = np.where(long, rng.normal(4.3, 0.42, 400), rng.normal(2.0, 0.28, 400))
    wait = np.where(long, 80 + 9 * (lasts - 4.3), 55 + 9 * (lasts - 2.0)) + rng.normal(0, 5, 400)
    return np.column_stack([lasts, wait]).round(1), long


def stripes(n: int = 600, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Three long and slanted clouds that lie close together."""
    rng = np.random.default_rng(seed)
    kind = np.arange(n) % 3
    along, across = rng.normal(0, 2.0, n), rng.normal(0, 0.3, n)
    return np.column_stack([along + across, along - across + 2.6 * kind]), kind


def mixture(X: np.ndarray, clouds: int, seed: int = 0) -> GaussianMixture:
    return GaussianMixture(clouds, n_init=5, random_state=seed).fit(X)


def best_number(X: np.ndarray, most: int = 6) -> dict[int, float]:
    """BIC: how badly the model fits, plus a price for every number it has to remember. Lower is better."""
    return {k: float(mixture(X, k).bic(X)) for k in range(1, most + 1)}


def compare(X: np.ndarray, truth: np.ndarray, k: int) -> tuple[float, float]:
    """The agreement with the truth: k-means, and the mixture."""
    return (adjusted_rand_score(truth, KMeans(k, n_init=10, random_state=0).fit_predict(X)), adjusted_rand_score(truth, mixture(X, k).predict(X)))


def strange(model: GaussianMixture, X: np.ndarray, new: np.ndarray, share: float = 0.01) -> np.ndarray:
    """True for values that are less likely than all but `share` of the known ones."""
    return model.score_samples(new) < np.quantile(model.score_samples(X), share)
