"""Attention by hand: a question looks at all the labels, and takes a mix of what fits best."""

import numpy as np


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def attend(question: np.ndarray, labels: np.ndarray, contents: np.ndarray,
           sharp: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Points for each label, shares that add up to 1, and a mix of the contents. O(questions · labels · numbers)."""
    sharp = 1 / np.sqrt(labels.shape[-1]) if sharp is None else sharp
    shares = softmax(sharp * question @ labels.T)
    return shares @ contents, shares


SHELVES = {
    "cooking": ([1.0, 0.0, 0.2], 24), "baking": ([0.9, 0.1, 0.1], 18),
    "travel": ([0.0, 1.0, 0.3], 40), "maps": ([0.1, 0.9, 0.0], 12), "poems": ([0.1, 0.1, 1.0], 9),
}


class Copier:
    """Learns to look at the right place. A row of cards is shown, and then the question: which card was on place number k?
    It must learn by itself that the place is what matters, and that the answer is what is on the card."""

    def __init__(self, places: int, cards: int, size: int = 16, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.places, self.cards = places, cards
        draw = lambda a, b: rng.normal(0, 0.3, (a, b))  # noqa: E731
        self.p = {"Q": draw(places, size), "K": draw(places + cards, size), "V": draw(places + cards, size), "O": draw(size, cards)}

    def forward(self, row: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
        """Each card is described by its place and by what is on it."""
        self.x = np.concatenate([np.eye(self.places), np.eye(self.cards)[row]], axis=1)
        self.k, self.labels, self.contents = k, self.x @ self.p["K"], self.x @ self.p["V"]
        self.mix, self.shares = attend(self.p["Q"][k], self.labels, self.contents)
        return softmax(self.mix @ self.p["O"]), self.shares

    def slopes(self, row: np.ndarray, k: int) -> dict[str, np.ndarray]:
        """The blame walks back to the question, to the labels, and to the contents."""
        answer, a = self.forward(row, k)
        wrong = answer.copy()
        wrong[row[k]] -= 1
        g = {n: np.zeros_like(v) for n, v in self.p.items()}
        g["O"] = np.outer(self.mix, wrong)
        blame = self.p["O"] @ wrong
        g["V"] = self.x.T @ np.outer(a, blame)
        points = self.contents @ blame
        points = a * (points - a @ points) / np.sqrt(len(blame))
        g["Q"][k], g["K"] = points @ self.labels, self.x.T @ np.outer(points, self.p["Q"][k])
        return g

    def fit(self, steps: int = 6000, rate: float = 0.1, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        for _ in range(steps):
            g = self.slopes(rng.integers(0, self.cards, self.places), int(rng.integers(self.places)))
            for n, v in g.items():
                self.p[n] -= rate * v

    def right(self, tries: int = 500, seed: int = 1) -> float:
        rng, hits = np.random.default_rng(seed), 0
        for _ in range(tries):
            row, k = rng.integers(0, self.cards, self.places), int(rng.integers(self.places))
            hits += self.forward(row, k)[0].argmax() == row[k]
        return hits / tries
