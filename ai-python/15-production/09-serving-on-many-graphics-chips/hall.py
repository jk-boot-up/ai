"""A thousand visitors and one very big model: how a model is shared among many graphics chips, and what that takes."""

from dataclasses import dataclass
from math import ceil

import numpy as np

GB = 1e9


@dataclass
class Model:
    """A very big model, described by a few numbers."""

    name: str
    weights: float  # how many numbers it has
    bytes_each: float  # how much room each of them takes
    layers: int
    width_kv: int  # numbers that are remembered for each word, in each layer

    @property
    def size(self) -> float:
        return self.weights * self.bytes_each

    def memory(self, words: int) -> float:
        """What has to be remembered for one conversation: for each word, in each layer, two rows of numbers with two bytes each."""
        return words * self.layers * 2 * self.width_kv * 2


@dataclass
class Chip:
    name: str
    room: float  # bytes
    reads: float  # bytes a second from its own memory
    watts: float


BIG = Model("very big", 400e9, 1, 120, 1024)
SMALL = Model("small", 1.7e9, 0.6, 28, 1024)
CENTRE = Chip("a chip for data centres", 80 * GB, 3000 * GB, 700)
LAPTOP = Chip("this laptop", 6 * GB, 100 * GB, 20)


def fits(m: Model, c: Chip, spare: float = 0.1) -> bool:
    return m.size < c.room * (1 - spare)


def chips_for_one_copy(m: Model, c: Chip, spare: float = 0.3) -> int:
    """How many chips have to stand together so that the model fits at all? Usually a power of two. Some room is kept free for conversations."""
    n = 1
    while m.size > n * c.room * (1 - spare):
        n *= 2
    return n


def visitors_for_one_copy(m: Model, c: Chip, chips: int, words: int) -> int:
    """How many conversations fit into the room that is left?"""
    return int((chips * c.room * 0.95 - m.size) / m.memory(words))


def copies(m: Model, c: Chip, visitors: int, words: int) -> tuple[int, int]:
    """How many copies of the model, and how many chips in all?"""
    n = chips_for_one_copy(m, c)
    k = ceil(visitors / visitors_for_one_copy(m, c, n, words))
    return k, k * n


def words_a_second(m: Model, c: Chip, chips: int) -> float:
    """At most, for one visitor: for each word, all the weights have to be read once."""
    return chips * c.reads / m.size


def split(w: np.ndarray, x: np.ndarray, chips: int) -> tuple[np.ndarray, list[int]]:
    """One layer, shared among several chips: each has a few rows of the table, calculates its part, and then they put the parts together."""
    parts = np.array_split(w, chips)
    return np.concatenate([p @ x for p in parts]), [p.size for p in parts]


def desks(questions: list[str], n: int, clever: bool) -> int:
    """Hands the visitors out to several copies. Whoever has the beginning of a conversation in memory does not have to read it again.
    Returns how many words have to be read."""
    known: list[set[str]] = [set() for _ in range(n)]
    read = 0
    for i, q in enumerate(questions):
        start, rest = q.split("|")
        d = next((k for k in range(n) if start in known[k]), i % n) if clever else i % n
        read += len(rest.split()) + (0 if start in known[d] else len(start.split()))
        known[d].add(start)
    return read
