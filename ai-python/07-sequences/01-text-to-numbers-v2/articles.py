"""Text to numbers with scikit-learn: sparse tables, pairs of words, pieces of words against typing mistakes, and hidden topics."""

import random

import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import Normalizer

PARTS = {
    "sport": (["the team", "the coach", "the striker", "the runner", "the goalkeeper", "the champion"],
              ["won the match", "scored a goal", "lost the final", "broke the record", "trained hard", "missed a penalty"],
              ["in the stadium", "at the games", "in extra time", "before the season", "against the rival", "in front of the fans"]),
    "weather": (["heavy rain", "the storm", "thick fog", "strong wind", "the first snow", "bright sunshine"],
                ["reached the coast", "covered the roads", "stays until friday", "moved to the north", "came overnight", "surprised the hikers"],
                ["in the mountains", "with cold air", "after a warm day", "near the sea", "with some hail", "in the valley"]),
    "money": (["the bank", "the company", "the market", "the minister", "the investor", "the shop"],
              ["raised prices", "sold its shares", "lost a million", "cut the wages", "expects a profit", "lowered interest rates"],
              ["this quarter", "because of the oil price", "before the tax reform", "after a weak year", "with new loans", "despite the debts"]),
}
EXTRAS = ["experts were surprised", "nobody had expected it", "more on this tomorrow", "many people talked about it", "it was the second time this year",
          "the town took notice"]


def newspaper(n: int, seed: int) -> tuple[list[str], list[str]]:
    """Articles put together from pieces. One in five also borrows a piece from another page, as real articles do."""
    r = random.Random(seed)
    texts, kinds = [], []
    for i in range(n):
        kind = list(PARTS)[i % 3]
        parts = [r.choice(p) for p in PARTS[kind]] + [r.choice(EXTRAS)]
        if r.random() < 0.2:
            parts[r.randrange(3)] = r.choice(PARTS[r.choice([k for k in PARTS if k != kind])][r.randrange(3)])
        texts.append(" ".join(parts))
        kinds.append(kind)
    return texts, kinds


def typos(text: str, r: random.Random, share: float = 1.0) -> str:
    """Swaps two letters in every longer word."""
    out = []
    for w in text.split():
        if len(w) > 3 and r.random() < share:
            i = r.randrange(len(w) - 1)
            w = w[:i] + w[i + 1] + w[i] + w[i + 2 :]
        out.append(w)
    return " ".join(out)


def sorter(pieces: bool = False) -> Pipeline:
    """Whole words, or pieces of three to five letters."""
    turn = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)) if pieces else TfidfVectorizer()
    return make_pipeline(turn, LogisticRegression(alpha=0.1))


def strongest_words(model: Pipeline, n: int = 4) -> dict[str, list[str]]:
    names, clf = model[0].get_feature_names_out(), model[-1]
    return {kind: [str(names[i]) for i in np.argsort(-row)[:n]] for kind, row in zip(clf.classes_, clf.coef_, strict=True)}


def pairs(text: str) -> list[str]:
    """The word pairs of a text: a little of the order is kept."""
    return list(map(str, CountVectorizer(ngram_range=(2, 2)).fit([text]).get_feature_names_out()))


def topics(texts: list[str], n: int = 3) -> np.ndarray:
    """Hidden topics: every article as only n numbers, found without knowing any page."""
    return make_pipeline(TfidfVectorizer(stop_words="english"), TruncatedSVD(n, random_state=0), Normalizer()).fit_transform(texts)
