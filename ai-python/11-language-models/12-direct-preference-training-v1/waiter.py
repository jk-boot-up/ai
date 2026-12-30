"""The same without a separate judge, by hand: a waiter with a table of next words learns directly from comparisons."""

import numpy as np

SAID = ["hello what would you like please", "hello what do you want", "what do you want now", "what would you like", "you want what now",
        "hello what would you like now", "what do you want please", "hello you want what"]
WORDS = ["<begin>", "<end>", *sorted({w for s in SAID for w in s.split()})]
NUMBER = {w: i for i, w in enumerate(WORDS)}
KIND, RUDE = {"hello", "would", "like", "please"}, {"want", "now"}


def numbers(sentence: str) -> list[int]:
    return [0, *(NUMBER[w] for w in sentence.split()), 1]


def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def habits() -> np.ndarray:
    """Counts which word follows which. The table holds points: the more, the likelier."""
    count = np.full((len(WORDS), len(WORDS)), 0.01)
    for s in SAID:
        n = numbers(s)
        np.add.at(count, (n[:-1], n[1:]), 1)
    return np.log(count)


def chance(table: np.ndarray, sentence: str) -> tuple[float, np.ndarray]:
    """The logarithm of the chance of a whole sentence, and how it changes with each place of the table."""
    n, p = numbers(sentence), softmax(table)
    slope = np.zeros_like(table)
    for a, b in zip(n[:-1], n[1:], strict=True):
        slope[a] -= p[a]
        slope[a, b] += 1
    return float(sum(np.log(p[a, b]) for a, b in zip(n[:-1], n[1:], strict=True))), slope


def say(table: np.ndarray, r: np.random.Generator, longest: int = 12) -> str:
    p, w, out = softmax(table), 0, []
    while len(out) < longest:
        w = int(r.choice(len(WORDS), p=p[w]))
        if w == 1:
            break
        out.append(WORDS[w])
    return " ".join(out)


def kindness(sentence: str) -> int:
    w = sentence.split()
    return len(KIND & set(w)) - 2 * len(RUDE & set(w))


def guests(table: np.ndarray, n: int, seed: int = 0) -> list[tuple[str, str]]:
    """The waiter says two things, and the guest says which one was nicer. If both are equally nice, the pair does not count."""
    r, pairs = np.random.default_rng(seed), []
    while len(pairs) < n:
        a, b = say(table, r), say(table, r)
        if kindness(a) != kindness(b):
            pairs.append((a, b) if kindness(a) > kindness(b) else (b, a))
    return pairs


def loss(table: np.ndarray, old: np.ndarray, pairs: list[tuple[str, str]], leash: float) -> tuple[float, np.ndarray]:
    """How much more has the liked sentence gained than the other one, compared with the old habits? That is what is to grow."""
    total, slope = 0.0, np.zeros_like(table)
    for good, bad in pairs:
        (g, gs), (b, bs) = chance(table, good), chance(table, bad)
        lead = leash * ((g - chance(old, good)[0]) - (b - chance(old, bad)[0]))
        total += np.log1p(np.exp(-lead))
        slope -= leash * (gs - bs) / (1 + np.exp(lead))              # the clearer the lead, the less there is to learn
    return total / len(pairs), slope / len(pairs)


def learn(old: np.ndarray, pairs: list[tuple[str, str]], leash: float = 1.0, steps: int = 60, rate: float = 1.0) -> tuple[np.ndarray, list[float]]:
    table, history = old.copy(), []
    for _ in range(steps):
        value, slope = loss(table, old, pairs, leash)
        table -= rate * slope
        history.append(value)
    return table, history


def average_kindness(table: np.ndarray, n: int = 500) -> float:
    r = np.random.default_rng(9)
    return float(np.mean([kindness(say(table, r)) for _ in range(n)]))


def distance(table: np.ndarray, old: np.ndarray, n: int = 500) -> float:
    """How far has it moved away from its old habits?"""
    r = np.random.default_rng(5)
    s = [say(table, r) for _ in range(n)]
    return float(np.mean([chance(table, x)[0] - chance(old, x)[0] for x in s]))


def variety(table: np.ndarray, n: int = 500) -> int:
    r = np.random.default_rng(3)
    return len({say(table, r) for _ in range(n)})
