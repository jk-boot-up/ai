"""Cleans a large pile of web pages with libraries: a learned nose for good texts, and twins found without comparing everybody with everybody."""

import random
from html.parser import HTMLParser

import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline

THINGS = {"bread": ["flour", "yeast", "oven", "dough"], "garden": ["seeds", "soil", "roots", "leaves"], "bicycle": ["chain", "pedal", "brake", "tyre"],
          "sea": ["harbour", "sail", "storm", "anchor"], "stars": ["telescope", "planet", "orbit", "moon"],
          "music": ["violin", "rhythm", "melody", "drum"]}
GOOD = ["The {a} needs some care, and it is worth taking your time.",
        "First, look at the {a}, and then turn to the {b}.",
        "My grandfather used to say that a good {a} lasts for a lifetime.",
        "If the {a} is too dry, the {b} will suffer.",
        "There are many reasons why the {a} may fail in winter.", "We learned in {n} that the {b} is older than the {a}.",
        "It took me {n} days to understand how the {a} works.", "After that, the {b} was better than ever before.",
        "Never put the {a} next to the {b}, because both would break."]
BAD = ["Best {a} cheap {a} buy {a} online.", "Click here for {a} {b} deals!", "Win a free {a} now, only {n} left!",
       "Top {n} {a} offers, order now.", "Subscribe, like and share for more {b}!",
       "Sale {a} sale {b} sale.", "Your {a} discount code is waiting."]


class Reader(HTMLParser):
    """Collects the text, and leaves out programs, menus and footers."""

    SKIP = ("script", "style", "nav", "footer")

    def __init__(self) -> None:
        super().__init__()
        self.parts, self.inside = [], 0

    def handle_starttag(self, tag: str, attrs: list) -> None:
        self.inside += tag in self.SKIP

    def handle_endtag(self, tag: str) -> None:
        self.inside -= tag in self.SKIP

    def handle_data(self, data: str) -> None:
        if not self.inside and data.strip():
            self.parts.append(data.strip())


def text_of(page: str) -> str:
    r = Reader()
    r.feed(page)
    return " ".join(r.parts)


def pile(n: int, seed: int = 0) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Invents web pages. Returns them, which ones are good, and from which other page each one was copied (-1: from none)."""
    r, pages, good, source = random.Random(seed), [], [], []
    for i in range(n):
        if i > 20 and r.random() < 0.25:
            j = r.randrange(i)
            while source[j] >= 0:
                j = source[j]
            t = text_of(pages[j]).split()
            for _ in range(r.randrange(3)):
                t[r.randrange(len(t))] = r.choice(["really", "very", "some"])
            pages.append(f"<html><nav>Copy | Paste</nav><p>{' '.join(t)}</p></html>")
            good.append(good[j])
            source.append(j)
            continue
        ok = r.random() < 0.5
        words = r.choice(list(THINGS.values()))
        lines = []
        for line in r.choices(GOOD if ok else BAD, k=r.randint(6, 9)):
            a, b = r.sample(words, 2)
            lines.append(line.format(a=a, b=b, n=r.randint(3, 1999)))
        pages.append(f"<html><nav>Home | Shop</nav><p>{' '.join(lines)}</p><footer>Cookies</footer></html>")
        good.append(ok)
        source.append(-1)
    return pages, np.array(good), np.array(source)


def nose(texts: list[str], good: np.ndarray) -> Pipeline:
    """Learns from a few pages that people have judged, what a good text looks like."""
    return make_pipeline(HashingVectorizer(n_features=2**14, ngram_range=(1, 2)), LogisticRegression(max_iter=500)).fit(texts, good)


def prints(texts: list[str], n: int = 64, group: int = 3, seed: int = 0) -> np.ndarray:
    """A fingerprint of 64 numbers for each text (MinHash). The more word groups two texts share, the more numbers are the same."""
    r, prime = np.random.default_rng(seed), 2**31 - 1
    a, b = r.integers(1, prime, n, dtype=np.int64), r.integers(0, prime, n, dtype=np.int64)
    out = np.empty((len(texts), n), np.int64)
    number: dict[tuple[str, ...], int] = {}
    for i, t in enumerate(texts):
        w = t.lower().split()
        ids = np.array([number.setdefault(tuple(w[k : k + group]), len(number) + 1) for k in range(max(len(w) - group + 1, 1))], np.int64)
        out[i] = ((ids[:, None] * a + b) % prime).min(0)
    return out


def twins(marks: np.ndarray, bands: int = 16, at_least: float = 0.6) -> tuple[list[tuple[int, int]], int]:
    """Puts texts whose fingerprints agree in one of the 16 parts into the same drawer, and only compares those in a drawer.
    Returns the pairs, and how many comparisons were needed."""
    drawers: dict[tuple, list[int]] = {}
    per, pairs = marks.shape[1] // bands, set()
    for i, m in enumerate(marks):
        for k in range(bands):
            drawer = drawers.setdefault((k, *m[k * per : (k + 1) * per].tolist()), [])
            pairs.update((j, i) for j in drawer)
            drawer.append(i)
    return sorted((i, j) for i, j in pairs if (marks[i] == marks[j]).mean() >= at_least), len(pairs)


def without_twins(n: int, pairs: list[tuple[int, int]]) -> np.ndarray:
    """Keeps only the first one of each group."""
    keep = np.ones(n, bool)
    for i, j in pairs:
        if keep[i]:
            keep[j] = False
    return keep
