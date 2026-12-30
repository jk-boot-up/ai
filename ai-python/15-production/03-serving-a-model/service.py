"""A model behind a web address: it is loaded once, checks every question, says who it is, and can be exchanged without closing the shop."""

import json
import threading
from contextlib import asynccontextmanager
from pathlib import Path

import numpy as np
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

STREETS = ["quiet", "normal", "busy"]


def houses(n: int = 400, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Flats with their size, floor and street, and the rent that is paid for them."""
    rng = np.random.default_rng(seed)
    x = np.stack([rng.uniform(20, 140, n), rng.integers(0, 8, n), rng.integers(0, 3, n)], 1)
    return x, 150 + 9 * x[:, 0] + 12 * x[:, 1] - 60 * x[:, 2] + rng.normal(0, 40, n)


def train(name: str, columns: int = 3) -> dict:
    """Learns a simple rule for the rent. What comes out is a small file, and that is all the service needs."""
    x, y = houses()
    a = np.c_[np.ones(len(x)), x[:, :columns]]
    w = np.linalg.lstsq(a, y, rcond=None)[0]
    return {"name": name, "weights": w.tolist() + [0.0] * (3 - columns)}


class Flat(BaseModel):
    """What a question has to look like. The library checks it before anybody calculates anything."""

    size: float = Field(gt=10, lt=300)
    floor: int = Field(ge=0, le=50)
    street: str = Field(pattern="^(quiet|normal|busy)$")


class Service:
    """Holds the model. It is exchanged in one go, so that no question ever meets half a model."""

    def __init__(self, file: Path) -> None:
        self.file, self.loads, self.answers, self.lock = file, 0, 0, threading.Lock()
        self.model: dict = {}

    def load(self) -> str:
        new = json.loads(self.file.read_text())
        if self.rent(Flat(size=50, floor=1, street="normal"), new) < 0:  # try it out first, and only then let people use it
            raise ValueError("this model says that people get money for living there")
        self.model = new
        self.loads += 1
        return new["name"]

    def rent(self, f: Flat, model: dict | None = None) -> float:
        w = (model or self.model)["weights"]
        return round(w[0] + w[1] * f.size + w[2] * f.floor + w[3] * STREETS.index(f.street), 0)


def build(file: Path) -> FastAPI:
    """The web service around the model: four addresses, and nothing else."""
    s = Service(file)

    @asynccontextmanager
    async def life(app: FastAPI):
        s.load()  # once, before the first visitor comes
        yield

    app = FastAPI(lifespan=life)
    app.state.service = s

    @app.get("/health")
    def health() -> dict:
        return {"ready": bool(s.model), "model": s.model.get("name")}

    @app.post("/rent")
    def rent(f: Flat) -> dict:
        with s.lock:
            s.answers += 1
        m = s.model
        return {"euros": s.rent(f, m), "model": m["name"]}

    @app.post("/reload")
    def reload(request: Request) -> dict:
        if request.client.host != "127.0.0.1":
            raise HTTPException(403, "only from this computer")
        try:
            return {"model": s.load()}
        except (ValueError, KeyError) as e:
            raise HTTPException(409, f"the old model stays: {e}") from e

    @app.get("/count")
    def count() -> dict:
        return {"answers": s.answers, "loads": s.loads}

    return app
