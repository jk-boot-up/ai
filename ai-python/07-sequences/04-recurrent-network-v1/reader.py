"""A network with a memory, by hand: it reads word after word, and the blame walks back through time."""

import random

import numpy as np

GOOD, BAD = ["good", "great", "lovely", "funny"], ["bad", "boring", "awful", "sad"]
THINGS, SMALL = ["film", "book", "song", "play"], ["really", "very", "quite", "just"]


def opinions(n: int, seed: int) -> list[tuple[list[str], int]]:
    """Short opinions. A "not" turns everything round, but only if it stands before the word."""
    r, out = random.Random(seed), []
    for i in range(n):
        likes, turned = i % 2, r.random() < 0.5
        word = r.choice(GOOD if likes != turned else BAD)
        s = ["the", r.choice(THINGS), "was"] + (["not"] if turned else []) + r.choices(SMALL, k=r.randrange(3)) + [word]
        if not turned and r.random() < 0.5:
            s += ["and", "not", "long"]                  # here, not has nothing to do with the opinion
        out.append((s, likes))
    return out


class Reader:
    """new memory = tanh(word + old memory). At the end, the memory says yes or no."""

    def __init__(self, words: list[str], memory: int = 16, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.place, n = {w: i for i, w in enumerate(words)}, len(words)
        self.p = {"E": rng.normal(0, 0.3, (n, memory)), "W": np.eye(memory) * 0.9 + rng.normal(0, 0.05, (memory, memory)), "b": np.zeros(memory),
                  "V": rng.normal(0, 0.3, memory), "c": np.zeros(1)}

    def read(self, sentence: list[str]) -> list[np.ndarray]:
        """The memory after each word. It begins empty."""
        h = [np.zeros(len(self.p["b"]))]
        for w in sentence:
            h.append(np.tanh(self.p["E"][self.place[w]] + h[-1] @ self.p["W"] + self.p["b"]))
        return h

    def likes(self, sentence: list[str]) -> float:
        z = float(self.read(sentence)[-1] @ self.p["V"] + self.p["c"][0])
        return 1 / (1 + np.exp(-z))

    def slopes(self, sentence: list[str], truth: int) -> tuple[dict[str, np.ndarray], list[float]]:
        """The blame starts at the end and walks back word by word. Also returns how much blame arrived at each word."""
        h = self.read(sentence)
        g = {k: np.zeros_like(v) for k, v in self.p.items()}
        wrong = 1 / (1 + np.exp(-float(h[-1] @ self.p["V"] + self.p["c"][0]))) - truth
        g["V"], g["c"] = wrong * h[-1], np.array([wrong])
        blame, arrived = wrong * self.p["V"], []
        for t in range(len(sentence), 0, -1):
            before = blame * (1 - h[t] ** 2)
            g["E"][self.place[sentence[t - 1]]] += before
            g["W"] += np.outer(h[t - 1], before)
            g["b"] += before
            arrived.append(float(np.linalg.norm(before)))
            blame = self.p["W"] @ before
        return g, arrived[::-1]

    def fit(self, data: list[tuple[list[str], int]], rounds: int = 12, rate: float = 0.1, limit: float = 1.0, seed: int = 0) -> None:
        """One sentence at a time. Steps that are too large are cut back."""
        r = random.Random(seed)
        for _ in range(rounds):
            for s, y in r.sample(data, len(data)):
                g, _ = self.slopes(s, y)
                size = np.sqrt(sum((v**2).sum() for v in g.values()))
                for k, v in g.items():
                    self.p[k] -= rate * v * min(1, limit / (size + 1e-12))

    def right(self, data: list[tuple[list[str], int]]) -> float:
        return float(np.mean([(self.likes(s) > 0.5) == y for s, y in data]))


class BagOfWords:
    """For comparison: adds up points for each word, and does not know the order."""

    def __init__(self, words: list[str]) -> None:
        self.w = dict.fromkeys(words, 0.0)

    def fit(self, data: list[tuple[list[str], int]], rounds: int = 20, rate: float = 0.05) -> None:
        for _ in range(rounds):
            for s, y in data:
                wrong = 1 / (1 + np.exp(-sum(self.w[x] for x in s))) - y
                for x in s:
                    self.w[x] -= rate * wrong

    def right(self, data: list[tuple[list[str], int]]) -> float:
        return float(np.mean([(sum(self.w[x] for x in s) > 0) == y for s, y in data]))
