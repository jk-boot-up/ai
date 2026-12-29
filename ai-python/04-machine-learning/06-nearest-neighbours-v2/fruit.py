"""Nearest neighbours with scikit-learn: a pipeline, a search for the best k, and a tree for quick answers."""

import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.neighbors import KDTree, KNeighborsClassifier
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import MinMaxScaler


def digits() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """1,797 handwritten digits that come with the library; each is a picture of 8 by 8 points, so 64 numbers."""
    X, y = load_digits(return_X_y=True)
    return train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)


def best_model(X: np.ndarray, y: np.ndarray) -> GridSearchCV:
    """Tries several numbers of neighbours, and equal or weighted votes, each with five exams."""
    model: Pipeline = make_pipeline(MinMaxScaler((0, 1)), KNeighborsClassifier())
    settings = {"kneighborsclassifier__n_neighbors": [1, 3, 5, 9, 25], "kneighborsclassifier__weights": ["uniform", "distance"]}
    return GridSearchCV(model, settings, cv=5).fit(X, y)


def distances_needed(points: np.ndarray, questions: np.ndarray, k: int = 5) -> float:
    """How many points a k-d tree has to look at for one question, on average.

    It opens all boxes that reach into the circle around the question on which the k-th neighbour lies.
    """
    tree = KDTree(points, leaf_size=20)
    radius = tree.query(questions, k)[0][:, -1]
    _, order, nodes, boxes = tree.get_arrays()
    low, high = np.asarray(boxes)
    leaves = np.flatnonzero(np.asarray(nodes["is_leaf"]))
    sizes = (nodes["idx_end"] - nodes["idx_start"])[leaves]
    looked = 0
    for question, r in zip(questions, radius, strict=True):
        gap = np.maximum(0, np.maximum(low[leaves] - question, question - high[leaves]))
        looked += int(sizes[np.sqrt((gap**2).sum(axis=1)) <= r].sum())
    return looked / len(questions)


def crowded(dimensions: int, n: int = 2000, seed: int = 0) -> float:
    """How far is the nearest point, compared with the farthest? Near 0: neighbours mean something. Near 1: all are equally far."""
    rng = np.random.default_rng(seed)
    points, question = rng.random((n, dimensions)), rng.random((20, dimensions))
    d = np.sqrt(((question[:, None, :] - points[None]) ** 2).sum(axis=2))
    return float((d.min(axis=1) / d.max(axis=1)).mean())
