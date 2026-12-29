"""Ridge and lasso from scikit-learn, with the price chosen by five exams."""

import warnings

import numpy as np
from sklearn.linear_model import LassoCV, LinearRegression, RidgeCV
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

PRICES = np.logspace(-4, 2, 25)


def curve(kind: str, degree: int = 11) -> Pipeline:
    """Powers of x, brought to one scale, then a line with no price ("none"), ridge or lasso."""
    last = {"none": LinearRegression(), "ridge": RidgeCV(PRICES, cv=5), "lasso": LassoCV(alphas=PRICES, cv=5, max_iter=50_000)}[kind]
    return make_pipeline(PolynomialFeatures(degree, include_bias=False), StandardScaler(), last)


def shopping(n: int, seed: int) -> tuple[np.ndarray, np.ndarray, list[str]]:
    """What a customer spends: 30 facts are known about each one, but only three of them matter."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, 30))
    names = ["income", "children", "distance", *[f"useless {i}" for i in range(1, 28)]]
    return X, 100 + 20 * X[:, 0] + 12 * X[:, 1] - 8 * X[:, 2] + rng.normal(0, 15, n), names


def line(kind: str) -> Pipeline:
    last = {"none": LinearRegression(), "ridge": RidgeCV(PRICES * 100, cv=5), "lasso": LassoCV(alphas=PRICES, cv=5)}[kind]
    return make_pipeline(StandardScaler(), last)


def train(model: Pipeline, X: np.ndarray, y: np.ndarray) -> Pipeline:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")            # the lasso complains about prices close to zero
        return model.fit(X, y)


def mistake(model: Pipeline, X: np.ndarray, y: np.ndarray) -> float:
    return float(np.sqrt(((model.predict(X) - y) ** 2).mean()))
