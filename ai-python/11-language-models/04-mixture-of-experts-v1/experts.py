"""Only the right specialists answer: a doorman sends every question to two of eight experts. By hand."""

import numpy as np


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def questions(n: int, topics: int = 8, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Questions from eight topics. In each topic, another rule holds. Returns the questions, the right answers, and the topics."""
    fixed, r = np.random.default_rng(42), np.random.default_rng(seed + 1)
    middle, rules = fixed.normal(0, 3, (topics, 6)), fixed.normal(0, 1, (topics, 6))
    t = r.integers(0, topics, n)
    x = middle[t] + r.normal(0, 0.7, (n, 6))
    return x, ((x - middle[t]) * rules[t]).sum(1) + 2 * np.sin(5 * t), t


class House:
    """A doorman (one table) and many experts, each with a simple rule of its own."""

    def __init__(self, experts: int = 8, asked: int = 2, inputs: int = 6, seed: int = 0) -> None:
        r = np.random.default_rng(seed)
        self.asked = asked
        self.door = r.normal(0, 0.1, (inputs + 1, experts))
        self.rules = r.normal(0, 0.1, (experts, inputs + 1))

    def answer(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Returns the answers, how much each expert counted (0 for those who were not asked), and what each would have said."""
        z = np.c_[x, np.ones(len(x))]
        points = z @ self.door
        limit = np.sort(points, axis=1)[:, -self.asked, None]
        share = softmax(np.where(points >= limit, points, -np.inf))
        said = z @ self.rules.T
        return (share * said).sum(1), share, said

    def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 60, rate: float = 0.05, fair: float = 0.0, seed: int = 0) -> list[float]:
        """Only the experts that were asked learn something. With `fair`, the doorman is told off if he always sends people to the same ones."""
        r, history = np.random.default_rng(seed), []
        for _ in range(rounds):
            total = 0.0
            for part in np.array_split(r.permutation(len(x)), len(x) // 32):
                z = np.c_[x[part], np.ones(len(part))]
                out, share, said = self.answer(x[part])
                off = out - y[part]
                blame = off[:, None] * share * (said - out[:, None])       # was this expert better or worse than the mixture?
                if fair:
                    all_ = softmax(z @ self.door)
                    crowd = all_.mean(0) * len(self.rules) - 1
                    blame = blame + fair * all_ * (crowd - (all_ * crowd).sum(1, keepdims=True))
                self.rules -= rate * (off[:, None] * share).T @ z / len(part)
                self.door -= rate * z.T @ blame / len(part)
                total += float((off**2).sum())
            history.append(total / len(x))
        return history

    def error(self, x: np.ndarray, y: np.ndarray) -> float:
        return float(((self.answer(x)[0] - y) ** 2).mean())
