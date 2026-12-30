"""Two kinds of search, and a second look at the results, in a shop for hikers."""

import math
from collections import Counter

import numpy as np

SHOP = {        # the thing itself, what it can have, and how people ask for it
    "rain": (["jacket", "coat"], ["hood", "zip", "buttons", "lining"], ["rain", "snow", "storm", "drizzle"]),
    "sleep": (["tent", "mattress"], ["pegs", "pump", "net", "sleeve"], ["night", "campsite", "nap", "guests"]),
    "cook": (["stove", "kettle"], ["gas", "lid", "handle", "whistle"], ["tea", "soup", "breakfast", "coffee"]),
    "light": (["lamp", "torch"], ["battery", "hook", "dimmer", "strap"], ["dark", "cave", "evening", "cellar"]),
    "carry": (["rucksack", "bag"], ["pockets", "wheels", "frame", "belt"], ["luggage", "shopping", "journey", "trip"]),
    "feet": (["boots", "sandals"], ["laces", "velcro", "spikes", "insoles"], ["feet", "walk", "beach", "mud"]),
}
SMALL = "i need something for the with a and my is it in of to".split()


def shelf() -> list[dict]:
    """72 articles. Each has a number, and two of the four extras of its kind."""
    out = []
    for kind, (things, extras, _) in SHOP.items():
        for thing in things:
            for i, a in enumerate(extras):
                for b in extras[i + 1:]:
                    n = len(out)
                    out.append({"kind": kind, "has": {a, b}, "code": f"kx{(n * 37 + 11) % 97 + 100}", "thing": thing})
    for a in out:
        a["text"] = f"{a['code']} {a['thing']} with {' and '.join(sorted(a['has']))}"
    return out


def questions(articles: list[dict], n: int = 40, seed: int = 0) -> dict[str, list[tuple[str, set[int]]]]:
    """Three kinds of questions, each with all the articles that would be right."""
    rng, kinds, out = np.random.default_rng(seed), list(SHOP), {"by number": [], "by meaning": [], "with a wish": []}
    for _ in range(n):
        a = articles[rng.integers(len(articles))]
        out["by number"].append((f"i need the {a['code']}", {i for i, b in enumerate(articles) if b["code"] == a["code"]}))
        k = kinds[rng.integers(len(kinds))]
        x, y = rng.choice(SHOP[k][2], 2, replace=False)
        out["by meaning"].append((f"something for the {x} and {y}", {i for i, b in enumerate(articles) if b["kind"] == k}))
        yes, no = rng.choice(SHOP[k][1], 2, replace=False)
        fits = {i for i, b in enumerate(articles) if b["kind"] == k and yes in b["has"] and no not in b["has"]}
        out["with a wish"].append((f"something for the {x} with {yes} without {no}", fits))
    return out


class ByWords:
    """The old search: shared words count, rare ones more than common ones."""

    def __init__(self, texts: list[str]) -> None:
        self.bags = [set(t.split()) for t in texts]
        seen = Counter(w for b in self.bags for w in b)
        self.rare = {w: math.log(1 + len(texts) / n) for w, n in seen.items() if w not in SMALL}

    def scores(self, question: str) -> np.ndarray:
        return np.array([sum(self.rare.get(w, 0) for w in set(question.split()) & b) for b in self.bags])


class ByMeaning:
    """The search on a map. The places of the words come from the company they keep in many conversations."""

    def __init__(self, texts: list[str], size: int = 12, n: int = 5000, seed: int = 0) -> None:
        rng, talk = np.random.default_rng(seed), []
        for _ in range(n):
            things, extras, asked = list(SHOP.values())[rng.integers(len(SHOP))]
            talk.append([*rng.choice(things + extras + asked, 4, replace=False), *rng.choice(SMALL, 3)])
        self.number = {w: i for i, w in enumerate(sorted({w for t in talk for w in t}))}
        there = np.zeros((n, len(self.number)))
        for row, t in enumerate(talk):
            there[row, [self.number[w] for w in t]] = 1
        together = there.T @ there
        np.fill_diagonal(together, 0)
        often = together.sum(0)
        with np.errstate(divide="ignore"):
            u, s, _ = np.linalg.svd(np.maximum(np.log(together * often.sum() / np.outer(often, often)), 0))
        self.place = u[:, :size] * np.sqrt(s[:size]) * np.log(n / there.sum(0))[:, None]
        self.table = np.array([self.of(t) for t in texts])

    def of(self, text: str) -> np.ndarray:
        known = [self.number[w] for w in text.split() if w in self.number]
        v = self.place[known].sum(0) if known else np.zeros(self.place.shape[1])
        return v / (np.linalg.norm(v) or 1)

    def scores(self, question: str) -> np.ndarray:
        return self.table @ self.of(question)


def ranking(scores: np.ndarray) -> list[int]:
    """The best first. Whoever has nothing at all in common is not on the list."""
    return [i for i in np.argsort(-scores, kind="stable").tolist() if scores[i] > 1e-9]


def together(*lists: list[int], calm: int = 10) -> list[int]:
    """Joins several lists without comparing their points: only the rank counts. Being at the top somewhere helps a lot."""
    points: Counter = Counter()
    for ranks in lists:
        for r, i in enumerate(ranks):
            points[i] += 1 / (calm + r)
    return [i for i, _ in points.most_common()]


def second_look(question: str, candidates: list[int], articles: list[dict]) -> list[int]:
    """Reads the question and each candidate side by side: what is wanted, and what is not? Too slow for the whole shop."""
    words, points = question.split(), []
    for rank, i in enumerate(candidates):
        p = -0.01 * rank                                                      # if nothing else decides, the old order stays
        for before, w in zip(["", *words[:-1]], words, strict=True):
            if w in articles[i]["has"]:
                p += -2 if before == "without" else 1
        points.append(p)
    return [candidates[j] for j in np.argsort(-np.array(points), kind="stable")]


def first_right(rank, asked: list[tuple[str, set[int]]]) -> float:
    """How often is the very first article right?"""
    return sum(bool(r := rank(q)) and r[0] in fits for q, fits in asked) / len(asked)
