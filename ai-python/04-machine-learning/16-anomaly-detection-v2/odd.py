"""Anomaly detection with scikit-learn: isolation forest and local outlier factor, measured with a few known cases."""

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import average_precision_score
from sklearn.neighbors import LocalOutlierFactor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

COLUMNS = ["hour", "amount", "kilometres from home", "payments in the last hour"]


def card(n: int = 5000, thefts: int = 25, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Payments with four numbers each. The second list marks the thefts; the models never see it."""
    rng = np.random.default_rng(seed)
    noon = rng.random(n) < 0.6
    hour = np.where(noon, rng.normal(12.5, 1, n), rng.normal(18.5, 1.5, n))
    amount = np.where(noon, rng.gamma(6, 2, n), rng.gamma(9, 6, n))
    X = np.column_stack([hour, amount, rng.exponential(4, n), rng.poisson(0.2, n)])
    odd = np.column_stack([rng.uniform(0, 24, thefts), rng.gamma(4, 16, thefts), rng.gamma(2, 14, thefts), rng.poisson(1.5, thefts)])
    all_, order = np.vstack([X, odd]), rng.permutation(n + thefts)
    return all_[order].round(1), (np.arange(n + thefts) >= n)[order]


def forest(X: np.ndarray) -> np.ndarray:
    """How odd each payment is: higher is odder."""
    return -IsolationForest(n_estimators=200, random_state=0).fit(X).score_samples(X)


def lonely(X: np.ndarray) -> np.ndarray:
    """How much thinner it is around a payment than around its neighbours."""
    model = make_pipeline(StandardScaler(), LocalOutlierFactor(35)).fit(X)
    return -model[-1].negative_outlier_factor_


def only_amount(X: np.ndarray) -> np.ndarray:
    """The simple rule that everybody thinks of first: large is odd."""
    return X[:, 1]


def found(score: np.ndarray, truth: np.ndarray, look_at: int) -> int:
    """How many thefts are among the oddest payments that a person looks at."""
    return int(truth[np.argsort(-score, kind="stable")[:look_at]].sum())


def quality(score: np.ndarray, truth: np.ndarray) -> float:
    """Average precision: 1 if all thefts come first, and the share of thefts for pure chance."""
    return float(average_precision_score(truth, score))
