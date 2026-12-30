"""Which settings gave that good result? A finished notebook with a page of charts, which a whole team can open."""

import hashlib
import logging
import os
import warnings
from pathlib import Path

os.environ |= {"MLFLOW_DISABLE_TELEMETRY": "true", "DO_NOT_TRACK": "true", "GIT_PYTHON_REFRESH": "quiet"}        # nothing leaves this computer

import mlflow  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.linear_model import Ridge  # noqa: E402
from sklearn.model_selection import KFold, cross_val_score  # noqa: E402
from sklearn.pipeline import make_pipeline  # noqa: E402
from sklearn.preprocessing import PolynomialFeatures  # noqa: E402

warnings.filterwarnings("ignore")
for name in ("mlflow", "alembic"):
    logging.getLogger(name).setLevel(logging.ERROR)


def bakery(n: int = 120, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """How warm it was, and how much ice cream was sold. A curve, and some chance."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n)
    return x[:, None], 50 + 30 * x + 25 * np.sin(3 * x) + rng.normal(0, 8, n)


def model(bends: int, calm: float):
    return make_pipeline(PolynomialFeatures(bends), Ridge(calm))


class Notebook:
    """One database file, and next to it a folder for the finished models."""

    def __init__(self, folder: Path) -> None:
        mlflow.set_tracking_uri(f"sqlite:///{folder / 'notebook.db'}")
        self.id = mlflow.create_experiment("ice cream", artifact_location=(folder / "models").as_uri())

    def attempt(self, x: np.ndarray, y: np.ndarray, bends: int, calm: float, who: str) -> str:
        """One attempt: five exams with different days, and everything about them is written down."""
        with mlflow.start_run(experiment_id=self.id, run_name=f"{bends} bends, calm {calm}") as r:
            mlflow.log_params({"bends": bends, "calm": calm})
            mlflow.set_tags({"who": who, "data": hashlib.sha256(x.tobytes() + y.tobytes()).hexdigest()[:8]})
            off = -cross_val_score(model(bends, calm), x, y, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_root_mean_squared_error")
            for i, o in enumerate(off):
                mlflow.log_metric("exam", float(o), step=i)                  # one point after the other, and the page makes a chart of them
            mlflow.log_metrics({"off": float(off.mean()), "spread": float(off.std())})
            m = model(bends, calm).fit(x, y)
            mlflow.log_dict({"weights": m[-1].coef_.tolist(), "start": float(m[-1].intercept_), "bends": bends}, "model.json")
            return r.info.run_id

    def table(self, question: str = "") -> pd.DataFrame:
        """Asks the notebook. The question is written almost like ordinary language."""
        t = mlflow.search_runs([self.id], filter_string=question, order_by=["metrics.off"])
        return t.rename(columns=lambda c: c.split(".")[-1])

    def fetch(self, run: str) -> dict:
        """Gets the finished model of an attempt out of the cupboard."""
        return mlflow.artifacts.load_dict(f"{mlflow.get_run(run).info.artifact_uri}/model.json")


def predict(saved: dict, x: float) -> float:
    return saved["start"] + sum(w * x**i for i, w in enumerate(saved["weights"]))


def good_enough(t: pd.DataFrame) -> pd.Series:
    """The simplest attempt that is hardly worse than the best one. Hardly means: less than its spread, shared among five exams."""
    best = t.iloc[0]
    close = t[t["off"] <= best["off"] + best["spread"] / np.sqrt(5)]
    return close.assign(n=close["bends"].astype(int)).sort_values(["n", "off"]).iloc[0]
