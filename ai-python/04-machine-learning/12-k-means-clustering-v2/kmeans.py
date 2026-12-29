"""k-means with scikit-learn: fewer colours for a picture, and groups of customers."""

import numpy as np
from sklearn.cluster import KMeans, MiniBatchKMeans
from sklearn.datasets import load_sample_image
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def picture(step: int = 4) -> np.ndarray:
    """A photo of a flower that comes with the library, smaller, with colours from 0 to 1."""
    return load_sample_image("flower.jpg")[::step, ::step].astype(float) / 255


def fewer_colours(image: np.ndarray, colours: int, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Learns the best few colours from some of the points, and paints every point with the nearest one. Also returns the colours."""
    points = image.reshape(-1, 3)
    model = MiniBatchKMeans(colours, n_init=3, batch_size=1024, random_state=seed).fit(points)
    return model.cluster_centers_[model.predict(points)].reshape(image.shape).clip(0, 1), model.cluster_centers_


def bytes_needed(image: np.ndarray, colours: int | None = None) -> int:
    """Three bytes for each point, or a small number for each point and one list of colours."""
    points = image.shape[0] * image.shape[1]
    if colours is None:
        return points * 3
    return int(np.ceil(points * np.ceil(np.log2(colours)) / 8)) + colours * 3


def customers(seed: int = 0) -> np.ndarray:
    """Visits in a month and money for each visit: regular small buyers, weekend shoppers, and rare big spenders."""
    rng = np.random.default_rng(seed)
    kinds = [(16, 6, 3, 2), (4, 55, 1.2, 10), (1.5, 160, 0.6, 25)]
    return np.vstack([np.column_stack([rng.normal(v, sv, 100), rng.normal(m, sm, 100)]) for v, m, sv, sm in kinds]).clip(0.5).round(1)


def judge(X: np.ndarray, k: int) -> float:
    """The silhouette: 1 if every point is much nearer to its own group than to the next one, 0 if groups touch."""
    Z = StandardScaler().fit_transform(X)
    return float(silhouette_score(Z, KMeans(k, n_init=10, random_state=0).fit_predict(Z)))


def groups(X: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
    """The middle of each group in the units of the customers, the most frequent visitors first, and the group of each customer."""
    scaler = StandardScaler().fit(X)
    model = KMeans(k, n_init=10, random_state=0).fit(scaler.transform(X))
    centres = scaler.inverse_transform(model.cluster_centers_)
    order = np.argsort(-centres[:, 0])
    return centres[order], np.argsort(order)[model.labels_]
