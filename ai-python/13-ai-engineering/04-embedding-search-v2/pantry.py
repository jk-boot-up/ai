"""Finding a recipe by meaning, with a finished model that has read far more than we could ever tell it.

Its answers are kept on a tape, the file places.json, so that everything also runs without the model. LIVE=1 asks it again.
"""

import json
import os
import urllib.request
from pathlib import Path

import numpy as np

NAME, ADDRESS, TAPE = "all-minilm", "http://127.0.0.1:11434/api/embed", Path(__file__).parent / "places.json"
known: dict[str, list[float]] = json.loads(TAPE.read_text()) if TAPE.exists() else {}
RECIPES = {
    "lentil soup": "Simmer lentils, carrots and leek in broth for half an hour.",
    "chicken broth": "Boil a chicken with onions, and pour off the clear liquid.",
    "chocolate cake": "Melt dark chocolate with butter, add eggs and flour, and bake.",
    "apple tart": "Lay slices of apple on pastry, sprinkle with sugar, and bake.",
    "green salad": "Wash lettuce and cucumber, and add oil and vinegar.",
    "tomato salad": "Slice ripe tomatoes, and add basil and olive oil.",
    "oat porridge": "Cook oats in milk, and stir in some honey.",
    "scrambled eggs": "Stir eggs in a hot pan with a little butter.",
    "garlic noodles": "Boil noodles, and toss them in garlic and oil.",
    "lemonade": "Squeeze lemons, and add sugar, water and ice.",
    "peppermint tea": "Pour boiling water over fresh mint leaves.",
    "fish curry": "Fry chillies and ginger, add coconut milk and pieces of cod.",
}
QUESTIONS = [
    ("I have a cold and want something that warms me up", {"lentil soup", "chicken broth", "peppermint tea"}),
    ("a sweet surprise for a birthday party", {"chocolate cake", "apple tart"}),
    ("something light on a hot summer day", {"green salad", "tomato salad", "lemonade"}),
    ("what can I eat right after getting up", {"oat porridge", "scrambled eggs"}),
    ("I like it really spicy", {"fish curry"}),
    ("something cold to drink", {"lemonade"}),
    ("an Italian side dish", {"tomato salad", "garlic noodles"}),
    ("seafood", {"fish curry"}),
    ("a dessert with fruit", {"apple tart"}),
    ("spaghetti or something like it", {"garlic noodles"}),
    ("my stomach hurts, what should I drink", {"peppermint tea", "chicken broth"}),
    ("a dish for vegans with lots of protein", {"lentil soup"}),
]


def places(texts: list[str]) -> np.ndarray:
    """A place for each text: 384 numbers, a direction of length one. What is already on the tape is not asked again."""
    new = [t for t in dict.fromkeys(texts) if t not in known or os.environ.get("LIVE") == "1"]
    if new:
        body = json.dumps({"model": NAME, "input": new}).encode()
        with urllib.request.urlopen(urllib.request.Request(ADDRESS, body, {"Content-Type": "application/json"}), timeout=120) as r:
            known.update({t: [round(v, 4) for v in e] for t, e in zip(new, json.load(r)["embeddings"], strict=True)})
        TAPE.write_text(json.dumps(known))
    x = np.array([known[t] for t in texts])
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def alike(a: str, b: str) -> float:
    x, y = places([a, b])
    return float(x @ y)


class Shelf:
    """All recipes with their places. They are worked out together, and only once."""

    def __init__(self, recipes: dict[str, str]) -> None:
        self.names = list(recipes)
        self.table = places([f"{n}: {t}" for n, t in recipes.items()])

    def search(self, question: str, best: int = 3) -> list[tuple[str, float]]:
        near = self.table @ places([question])[0]
        return [(self.names[i], float(near[i])) for i in np.argsort(-near, kind="stable")[:best]]


def score(shelf: Shelf, best: int = 1) -> int:
    """For how many questions is something fitting among the first few?"""
    return sum(bool({n for n, _ in shelf.search(q, best)} & fits) for q, fits in QUESTIONS)
