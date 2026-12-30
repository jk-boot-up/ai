"""Why the second word comes faster than the first. By hand: keep what has already been worked out."""

import numpy as np


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


class Model:
    """A small untrained language model. Here it is not about what it writes, but about how much work that is."""

    def __init__(self, words: int = 50, size: int = 32, heads: int = 4, floors: int = 3, seed: int = 0) -> None:
        r, few = np.random.default_rng(seed), 1 / np.sqrt(size)
        self.words, self.heads, self.size = r.normal(size=(words, size)), heads, size
        self.floors = [{**{k: r.normal(0, few, (size, size)) for k in "QKVO"},
                        "W1": r.normal(0, few, (size, 4 * size)), "W2": r.normal(0, few / 2, (4 * size, size))} for _ in range(floors)]
        self.work = 0                                   # how many multiplications so far?

    def times(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Multiplies two tables, and counts the work."""
        self.work += a.shape[-2] * a.shape[-1] * b.shape[-1] * (a.shape[0] if a.ndim == 3 else 1)
        return a @ b

    def read(self, words: list[int], memory: list[tuple[np.ndarray, np.ndarray]] | None = None) -> np.ndarray:
        """Reads the words, and returns points for the next one. With a memory, `words` are only the new ones:
        the labels and contents of all earlier words are still there, and the new ones are added to them."""
        x, n = self.words[words], len(words)
        for i, p in enumerate(self.floors):
            q, k, v = (self.times(x, p[a]).reshape(n, self.heads, -1).transpose(1, 0, 2) for a in "QKV")
            if memory is not None:
                if len(memory) > i:
                    k, v = np.concatenate([memory[i][0], k], 1), np.concatenate([memory[i][1], v], 1)
                    memory[i] = (k, v)
                else:
                    memory.append((k, v))
            points = self.times(q, k.transpose(0, 2, 1)) / np.sqrt(k.shape[2])
            everybody = k.shape[1]
            points = np.where(np.tri(n, everybody, everybody - n, dtype=bool), points, -np.inf)
            x = x + self.times(self.times(softmax(points), v).transpose(1, 0, 2).reshape(n, -1), p["O"])
            x = x + self.times(np.maximum(self.times(x, p["W1"]), 0), p["W2"])
            x = x / np.sqrt((x**2).mean(-1, keepdims=True))
        return self.times(x[-1:], self.words.T)[0]


def write(m: Model, start: list[int], more: int, remember: bool) -> tuple[list[int], list[int]]:
    """Writes `more` words. Returns the text, and how much work each new word was."""
    text, work, memory = list(start), [], [] if remember else None
    new = text
    for _ in range(more):
        before = m.work
        points = m.read(new if remember else text, memory)
        work.append(m.work - before)
        text = [*text, int(points.argmax())]
        new = text[-1:]
    return text, work


def room(memory: list[tuple[np.ndarray, np.ndarray]]) -> int:
    """How many numbers are in the memory?"""
    return sum(k.size + v.size for k, v in memory)
