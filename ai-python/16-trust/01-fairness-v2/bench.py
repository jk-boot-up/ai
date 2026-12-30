"""Measuring and repairing fairness with a finished library: many groups at once, and three places at which you can step in."""

import warnings

import numpy as np
import pandas as pd
from fairlearn.metrics import MetricFrame, count, selection_rate, true_positive_rate
from fairlearn.postprocessing import ThresholdOptimizer
from fairlearn.reductions import ExponentiatedGradient, TruePositiveRateParity
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

warnings.filterwarnings("ignore")
COLUMNS = ["savings", "income", "street", "years"]


def people(n: int = 12_000, seed: int = 0) -> pd.DataFrame:
    """Two parts of a town, and young and older people. All of them pay back equally often. But for the young ones in the valley, the papers look the worst."""
    rng = np.random.default_rng(seed)
    valley, young = rng.random(n) < 0.4, rng.random(n) < 0.35
    careful = rng.normal(0, 1, n)  # what really counts, and what nobody can see
    return pd.DataFrame(
        {
            "savings": careful + rng.normal(0, 0.6, n) - 0.3 * valley - 0.2 * young - 0.9 * (valley & young),
            "income": careful + rng.normal(0, 1, n) - 0.2 * young,
            "street": np.where(valley, 1.0, -1.0) + rng.normal(0, 0.7, n),
            "years": np.where(young, 2.0, 12.0) + rng.normal(0, 2, n),
            "part": np.where(valley, "valley", "hill"),
            "age": np.where(young, "young", "older"),
            "pays": rng.random(n) < 1 / (1 + np.exp(-(1.8 * careful + 0.4))),
        }
    )


def clerks(p: pd.DataFrame, seed: int = 1) -> np.ndarray:
    """The old decisions, from which the model learns."""
    luck = np.random.default_rng(seed).normal(0, 0.5, len(p))
    return (p["savings"] + 0.6 * p["income"] + luck > -0.2).to_numpy()


def measure(p: pd.DataFrame, yes: np.ndarray, groups: list[str]) -> pd.DataFrame:
    """One table with a line for each group, and for each combination of groups."""
    m = MetricFrame(
        metrics={"people": count, "yes": selection_rate, "good": true_positive_rate}, y_true=p["pays"], y_pred=yes, sensitive_features=p[groups]
    )
    return m.by_group


def gap(p: pd.DataFrame, yes: np.ndarray, groups: list[str]) -> float:
    """The difference between the best and the worst group, among those who would pay back."""
    t = measure(p, yes, groups)["good"]
    return float(t.max() - t.min())


def both(p: pd.DataFrame) -> pd.Series:
    return p["part"] + ", " + p["age"]


def plain(p: pd.DataFrame, answer: np.ndarray) -> LogisticRegression:
    return LogisticRegression().fit(p[COLUMNS], answer)


def while_learning(p: pd.DataFrame, answer: np.ndarray, allowed: float) -> ExponentiatedGradient:
    """Steps in during the learning: be as right as you can, but the groups may only differ by so much."""
    return ExponentiatedGradient(LogisticRegression(), TruePositiveRateParity(difference_bound=allowed), max_iter=20).fit(
        p[COLUMNS], answer, sensitive_features=both(p)
    )


def afterwards(m: LogisticRegression, p: pd.DataFrame, answer: np.ndarray) -> ThresholdOptimizer:
    """Steps in at the end: the model stays as it is, and each group gets a limit of its own. For that, you have to ask everybody for their group."""
    return ThresholdOptimizer(estimator=m, constraints="true_positive_rate_parity", prefit=True, predict_method="predict_proba").fit(
        p[COLUMNS], answer, sensitive_features=both(p)
    )


def right(p: pd.DataFrame, yes: np.ndarray) -> float:
    return float(accuracy_score(p["pays"], yes))
