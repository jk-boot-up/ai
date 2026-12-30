"""Which settings gave that good result? A notebook that writes everything down by itself."""

import hashlib
import json
from pathlib import Path

import numpy as np


def bakery(n: int = 120, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """How warm it was, and how much ice cream was sold. A curve, and some chance."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n)
    return x, 50 + 30 * x + 25 * np.sin(3 * x) + rng.normal(0, 8, n)


def fingerprint(*data: np.ndarray) -> str:
    """A short name for the data. If a single number changes, the name is completely different."""
    return hashlib.sha256(b"".join(np.ascontiguousarray(d).tobytes() for d in data)).hexdigest()[:8]


def train(x: np.ndarray, y: np.ndarray, settings: dict) -> float:
    """Fits a curve, and says by how much it is off for days it has not seen."""
    order = np.random.default_rng(settings["seed"]).permutation(len(x))
    learn, check = order[: len(x) * 2 // 3], order[len(x) * 2 // 3:]
    table = np.vander(x, settings["bends"] + 1)
    a = table[learn]
    w = np.linalg.solve(a.T @ a + settings["calm"] * np.eye(a.shape[1]), a.T @ y[learn])
    return float(np.sqrt(np.mean((table[check] @ w - y[check]) ** 2)))


class Notebook:
    """One line for each attempt, in a simple file. Lines are only ever added, and never changed."""

    def __init__(self, file: Path) -> None:
        self.file = file

    def run(self, x: np.ndarray, y: np.ndarray, **settings) -> dict:
        """Trains, and writes down everything needed to do it again. Nobody has to remember to do so."""
        entry = {"run": len(self.read()) + 1, "settings": settings, "data": fingerprint(x, y), "off": train(x, y, settings)}
        with self.file.open("a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry

    def read(self) -> list[dict]:
        return [json.loads(line) for line in self.file.read_text().splitlines()] if self.file.exists() else []

    def best(self, n: int = 1) -> list[dict]:
        return sorted(self.read(), key=lambda e: e["off"])[:n]

    def again(self, run: int, x: np.ndarray, y: np.ndarray) -> tuple[bool, float]:
        """Repeats an old attempt. Is it still the same data, and what comes out?"""
        entry = next(e for e in self.read() if e["run"] == run)
        return entry["data"] == fingerprint(x, y), train(x, y, entry["settings"])


def different(a: dict, b: dict) -> dict[str, tuple]:
    """What is not the same in two attempts?"""
    return {k: (a["settings"].get(k), b["settings"].get(k)) for k in sorted(a["settings"] | b["settings"]) if a["settings"].get(k) != b["settings"].get(k)}


def by_setting(entries: list[dict], name: str) -> dict:
    """The average for each value of a setting, and how much luck is in it: the best and the worst."""
    out: dict = {}
    for e in entries:
        out.setdefault(e["settings"][name], []).append(e["off"])
    return {k: (float(np.mean(v)), min(v), max(v)) for k, v in sorted(out.items())}
