"""Cutting a manual into pieces that make sense, in four ways."""

import math
import re
from collections import Counter

MANUAL = """# Before the first cup
Rinse the water tank with clear water. Then let two cups of hot water run through the machine without any coffee. Pour them away.
# Making coffee
Put a cup under the spout and press the round button. A small cup takes about 25 seconds. If you want a large cup, press the button twice.
# Making milk foam
Fill the jug with cold milk up to the line. Hold the steam pipe just below the surface. Stop as soon as the jug feels hot, at about 65 degrees.
# Cleaning the machine
Empty the drawer for used coffee every evening. Wash the drip tray once a week with warm water. It must never go into the dishwasher.
# Cleaning the milk pipe
Wipe the pipe with a damp cloth right after use. If dried milk is blocking it, put it into warm water for 10 minutes. Never use a needle.
# Removing limescale
The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water \
and pour it into the tank. Press the round button for five seconds to start. This takes 30 minutes, and you must not switch the machine off during this time.
# The red lamp
A red lamp that blinks means that the tank is empty. If it stays on, the machine is too hot. Switch it off \
and wait for 20 minutes. If the lamp is still on after that, call the workshop.
# Going on holiday
Empty the tank and pull out the plug. Leave the lid open so that no mould can grow. When you come back, rinse the machine as you did before the first cup.
# Guarantee
The guarantee lasts for two years from the day you bought the machine. Keep the receipt. Damage caused by limescale is not covered."""

QUESTIONS = [     # a question, and everything that has to be in the piece for a complete answer
    ("how long does removing limescale take", ["limescale", "30 minutes"]),
    ("can the drip tray go into the dishwasher", ["drip tray", "never go into the dishwasher"]),
    ("what does it mean when the red lamp blinks", ["red lamp", "blinks", "tank is empty"]),
    ("what if the red lamp stays on", ["red lamp", "stays on", "too hot", "wait for 20 minutes"]),
    ("how do i make a large cup of coffee", ["large cup", "press the button twice"]),
    ("how hot should the milk foam be", ["milk", "65 degrees"]),
    ("dried milk is blocking the pipe", ["dried milk", "warm water for 10 minutes"]),
    ("how long does the guarantee last", ["guarantee", "two years"]),
    ("why leave the lid open on holiday", ["holiday", "lid open", "mould"]),
    ("how do i start removing limescale", ["limescale", "five seconds to start"]),
    ("may i switch the machine off while removing limescale", ["limescale", "must not switch the machine off"]),
    ("what must i do before the first cup", ["first cup", "Rinse", "two cups of hot water"]),
]


def by_length(text: str, letters: int = 200, overlap: int = 0) -> list[str]:
    """Cuts like a pair of scissors with closed eyes: always after the same number of letters."""
    flat, step = " ".join(text.split()), letters - overlap
    return [flat[i:i + letters] for i in range(0, max(1, len(flat) - overlap), step)]


def sentences(text: str) -> list[str]:
    return [s for line in text.splitlines() for s in ([line] if line.startswith("#") else re.split(r"(?<=[.?!]) ", line)) if s]


def by_sentences(text: str, letters: int = 200) -> list[str]:
    """Never cuts through a sentence, but does not care where a new topic begins."""
    out = [""]
    for s in sentences(text):
        if out[-1] and len(out[-1]) + len(s) + 1 > letters:
            out.append("")
        out[-1] = f"{out[-1]} {s}".strip()
    return out


def by_topic(text: str, letters: int = 400) -> list[str]:
    """One piece for each heading. If it gets too long, it is cut between two sentences, and each part gets the heading again."""
    out = []
    for part in re.split(r"(?m)^# ", text)[1:]:
        heading, body = part.strip().split("\n", 1)
        out += [f"{heading}: {piece}" for piece in by_sentences(body, letters - len(heading) - 2)]
    return out


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


class Search:
    """Finds the piece that shares the most telling words with the question. Rare words count more than common ones."""

    def __init__(self, pieces: list[str]) -> None:
        self.pieces, self.bags = pieces, [Counter(words(p)) for p in pieces]
        seen = Counter(w for b in self.bags for w in b)
        self.rare = {w: math.log(1 + len(pieces) / n) for w, n in seen.items()}
        self.usual = sum(b.total() for b in self.bags) / len(self.bags)

    def score(self, question: str, bag: Counter) -> float:
        long = 0.5 + 0.5 * bag.total() / self.usual
        return sum(self.rare[w] * bag[w] / (bag[w] + long) for w in set(words(question)) if w in bag)

    def best(self, question: str) -> str:
        return max(self.pieces, key=lambda p: self.score(question, self.bags[self.pieces.index(p)]))


def complete(piece: str, needed: list[str]) -> bool:
    return all(n.lower() in piece.lower() for n in needed)


def grade(pieces: list[str]) -> int:
    """For how many questions is the whole answer in the piece that was found?"""
    s = Search(pieces)
    return sum(complete(s.best(q), needed) for q, needed in QUESTIONS)


def to_read(pieces: list[str]) -> float:
    """How many words the model has to read for one question, on average."""
    s = Search(pieces)
    return sum(len(words(s.best(q))) for q, _ in QUESTIONS) / len(QUESTIONS)
