"""Several readers look at the same sentence, each of them for something else. By hand."""

import numpy as np

KINDS = {"the": "article", "a": "article", "old": "quality", "small": "quality", "red": "quality", "dog": "noun", "man": "noun", "ball": "noun",
         "bites": "verb", "throws": "verb", "he": "pronoun", "it": "pronoun"}
ORDER = ["article", "quality", "noun", "verb", "pronoun"]


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def describe(sentence: str, places: int = 12) -> np.ndarray:
    """Each word as numbers: which kind of word it is, and at which place it stands."""
    words = sentence.split()
    return np.concatenate([np.eye(len(ORDER))[[ORDER.index(KINDS[w]) for w in words]], np.eye(places)[: len(words)]], axis=1)


def many_heads(X: np.ndarray, Q: np.ndarray, K: np.ndarray, V: np.ndarray, O: np.ndarray, heads: int) -> tuple[np.ndarray, np.ndarray]:
    """Splits the numbers into `heads` equal parts. Each head looks with its own part, and at the end everything is put together again and mixed."""
    n, size = len(X), Q.shape[1] // heads

    def split(T: np.ndarray) -> np.ndarray:
        return (X @ T).reshape(n, heads, size).transpose(1, 0, 2)
    q, k, v = split(Q), split(K), split(V)
    shares = softmax(q @ k.transpose(0, 2, 1) / np.sqrt(size))
    return (shares @ v).transpose(1, 0, 2).reshape(n, heads * size) @ O, shares


def three_readers(places: int = 12, sharp: float = 12.0) -> tuple[np.ndarray, np.ndarray]:
    """Question and label tables, set by hand. One reader looks at the word before, one at the next noun-like word around it, and one at the verb."""
    kinds, size = len(ORDER), places
    Q, K = np.zeros((kinds + places, 3 * size)), np.zeros((kinds + places, 3 * size))
    for p in range(places):                             # the neighbour: ask for place p - 1, and show your own place
        Q[kinds + p, max(p - 1, 0)] = sharp
        K[kinds + p, p] = sharp / 3
    noun, verb = ORDER.index("noun"), ORDER.index("verb")
    Q[:kinds, size] = sharp                             # the thing: everybody asks for nouns ...
    K[noun, size] = sharp / 3
    for p in range(places):                             # ... and rather for those that are close by, and not behind
        for o in range(places):
            Q[kinds + p, size + 1 + o % (size - 1)] += sharp / 4 * np.exp(-abs(o - p - 0.6))
        K[kinds + p, size + 1 + p % (size - 1)] = sharp / 4
    Q[:kinds, 2 * size] = sharp                         # the action: everybody asks for the verb
    K[verb, 2 * size] = sharp / 3
    return Q, K


def weights(size: int, heads: int) -> dict[str, int]:
    """Four tables, however many heads there are."""
    assert size % heads == 0
    return {"question": size * size, "label": size * size, "content": size * size, "mix": size * size}
