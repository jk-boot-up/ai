"""Every word looks at every other word, by hand, and comes back with a new meaning."""

import numpy as np

# four simple numbers for each word: is it about money, about water, about people, does it do something
WORDS = {
    "the": [0.0, 0.0, 0.0, 0.0], "bank": [1.0, 1.0, 0.0, 0.0], "river": [0.0, 2.0, 0.0, 0.0], "money": [2.0, 0.0, 0.0, 0.0],
    "fisher": [0.0, 1.5, 1.0, 0.0], "sits": [0.0, 0.0, 0.3, 1.0], "on": [0.0, 0.0, 0.0, 0.0], "takes": [0.0, 0.0, 0.3, 1.0],
    "from": [0.0, 0.0, 0.0, 0.0], "clerk": [1.5, 0.0, 1.0, 0.0], "my": [0.0, 0.0, 0.3, 0.0],
}


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def numbers(sentence: str) -> np.ndarray:
    return np.array([WORDS[w] for w in sentence.split()])


def self_attention(X: np.ndarray, Q: np.ndarray, K: np.ndarray, V: np.ndarray, only_back: bool = False) -> tuple[np.ndarray, np.ndarray]:
    """Each word asks a question, shows a label and offers a content, all made from itself. O(n² · d) for n words.
    With `only_back`, nobody may look at words that are still to come."""
    q, k, v = X @ Q, X @ K, X @ V
    points = q @ k.T / np.sqrt(k.shape[1])
    if only_back:
        points = np.where(np.tri(len(X), dtype=bool), points, -np.inf)
    shares = softmax(points)
    return shares @ v, shares


def simple(sharp: float = 2.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Tables without any training: everybody asks for what is like themselves, and takes it as it is."""
    return np.eye(4) * sharp, np.eye(4), np.eye(4)


def alike(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))
