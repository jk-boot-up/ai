"""A quick helper guesses, and the big model checks. By hand, with the proof that nothing changes in the result."""

from collections import Counter, defaultdict

import numpy as np

TEXT = ("the old man went to the sea and the sea was calm . the old man had a boat and the boat was old . the man went home and the sun went down . "
        "the sun was red and the sea was red . a bird sat on the boat and the bird sang . the man gave the bird a fish and the bird was happy . "
        "the next day the man went to the sea and the bird went with the man . the sea was wild and the boat went down . the bird sang and a big ship came . "
        "the man was happy and the bird was happy and the big ship went home .").split()
WORDS = sorted(set(TEXT))
NUMBER = {w: i for i, w in enumerate(WORDS)}


class Counted:
    """A language model that only counts: what came after the last `back` words? If it does not know them, it looks at fewer words."""

    def __init__(self, back: int) -> None:
        self.back, self.asked, self.seen = back, 0, defaultdict(Counter)
        for n in range(back + 1):
            for i in range(n, len(TEXT)):
                self.seen[tuple(TEXT[i - n : i])][TEXT[i]] += 1

    def chances(self, words: list[str]) -> np.ndarray:
        out = np.full(len(WORDS), 0.02)
        for n in range(self.back + 1):
            for w, c in self.seen.get(tuple(words[len(words) - n :]), {}).items():
                out[NUMBER[w]] += c * 6.0**n
        return out / out.sum()

    def read(self, words: list[str], last: int) -> list[np.ndarray]:
        """One call: the chances after each of the last places. A large network calculates all of them at once, so it costs only one call."""
        self.asked += 1
        return [self.chances(words[: len(words) - i]) for i in range(last, -1, -1)]


def alone(big: Counted, start: list[str], more: int, r: np.random.Generator) -> list[str]:
    """One call of the big model for every word."""
    out = list(start)
    for _ in range(more):
        out.append(WORDS[r.choice(len(WORDS), p=big.read(out, 0)[0])])
    return out


def check(p: np.ndarray, q: np.ndarray, guess: int, r: np.random.Generator) -> tuple[bool, int]:
    """The helper guessed with the chances q, and the big model has p. If p is at least as large, the guess counts. Otherwise only sometimes.
    If it does not, a word is drawn from what the helper had given too little."""
    if r.random() < p[guess] / q[guess]:
        return True, guess
    rest = np.maximum(p - q, 0)
    return False, int(r.choice(len(p), p=rest / rest.sum()))


def together(big: Counted, small: Counted, start: list[str], more: int, r: np.random.Generator, ahead: int = 4) -> tuple[list[str], int]:
    """The helper runs ahead by some words, and the big model checks all of them with one call. Returns the text, and how many guesses counted."""
    out, counted = list(start), 0
    while len(out) < len(start) + more:
        guesses, qs = [], []
        for _ in range(ahead):
            q = small.chances(out + [WORDS[g] for g in guesses])
            qs.append(q)
            guesses.append(int(r.choice(len(q), p=q)))
        ps = big.read(out + [WORDS[g] for g in guesses], ahead)
        for p, q, g in zip(ps, qs, guesses, strict=False):
            ok, w = check(p, q, g, r)
            out.append(WORDS[w])
            counted += ok
            if not ok:
                break
        else:
            out.append(WORDS[r.choice(len(WORDS), p=ps[-1])])          # everything was right: the big model gives one more for free
    return out[: len(start) + more], counted


def agreement(p: np.ndarray, q: np.ndarray) -> float:
    """How often does a guess count? Exactly as often as both have shares in common."""
    return float(np.minimum(p, q).sum())
