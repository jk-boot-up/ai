"""Finished scissors from a library: for headings, for long texts and for programs."""

import math
import re

from langchain_text_splitters import Language, MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from model import places

MANUAL = """# Making coffee
## Small and large cups
Put a cup under the spout and press the round button. A small cup takes about 25 seconds. For a large cup, press the button twice.
## Milk foam
Fill the jug with cold milk up to the line. Hold the steam pipe just below the surface. Stop as soon as the jug feels hot, at about 65 degrees.
# Cleaning
## Every day
Empty the drawer for used coffee every evening, and rinse the water tank. Wipe the steam pipe with a damp cloth right after use.
## Limescale
The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water, and pour it into the tank. \
Press the round button for five seconds to start. It takes 30 minutes, and you must not switch the machine off during this time.
# Trouble
## Lamps
| lamp | what it means | what to do |
|---|---|---|
| red, blinking | the tank is empty | fill in water |
| red, all the time | the machine is too hot | wait for 20 minutes |
| yellow | the drawer is full | empty the drawer |
## No coffee comes out
Check whether the tank sits firmly in its place. If dried milk is blocking the pipe, put it into warm water for 10 minutes.
# Guarantee
## How long
It lasts for two years from the day you bought the machine. Keep the receipt."""

QUESTIONS = [
    ("How long does it take to remove limescale?", ["limescale", "30 minutes"]),
    ("The red lamp is on all the time, what should I do?", ["what to do", "too hot", "wait for 20 minutes"]),
    ("What does a blinking red lamp mean?", ["what it means", "tank is empty"]),
    ("How do I get a big cup of coffee?", ["large cup", "press the button twice"]),
    ("How hot should the milk be?", ["milk", "65 degrees"]),
    ("How long is the guarantee?", ["guarantee", "two years"]),
    ("Dried milk is blocking the pipe.", ["dried milk", "10 minutes"]),
    ("What does the yellow lamp mean?", ["what it means", "drawer is full"]),
    ("What has to be emptied every evening?", ["every day", "drawer"]),
    ("How do I start removing limescale?", ["limescale", "five seconds"]),
]

PROGRAM = '''def price(cups, size):
    """What do so many cups cost?"""
    each = 2.5 if size == "small" else 3.5
    return cups * each


class Till:
    def __init__(self):
        self.total = 0

    def add(self, cups, size):
        self.total += price(cups, size)
        return self.total
'''


def blind(text: str, letters: int = 160) -> list[str]:
    return [text[i : i + letters] for i in range(0, len(text), letters)]


def gentle(text: str, letters: int = 160) -> list[str]:
    """Tries to cut at an empty line first, then at the end of a line, then between two sentences, and only then between two words."""
    return RecursiveCharacterTextSplitter(chunk_size=letters, chunk_overlap=0, separators=["\n\n", "\n", ". ", " "], keep_separator="end").split_text(
        text
    )


def by_headings(text: str) -> list[str]:
    """Cuts at the headings, and writes the whole path of headings in front of each piece."""
    parts = MarkdownHeaderTextSplitter([("#", "chapter"), ("##", "section")]).split_text(text)
    return [f"{p.metadata['chapter']}, {p.metadata['section']}: {p.page_content}" for p in parts]


def programs(text: str, letters: int = 160) -> list[str]:
    """Knows where a function begins, and does not cut through it if it can be avoided."""
    return RecursiveCharacterTextSplitter.from_language(Language.PYTHON, chunk_size=letters, chunk_overlap=0).split_text(text)


def best(pieces: list[str], questions: list[str]) -> list[str]:
    """The nearest piece for each question, found by meaning."""
    near = places(questions) @ places(pieces).T
    return [pieces[i] for i in near.argmax(1)]


def complete(piece: str, needed: list[str]) -> bool:
    flat = re.sub(r"\s+", " ", piece).lower()
    return all(n.lower() in flat for n in needed)


def grade(pieces: list[str]) -> int:
    found = best(pieces, [q for q, _ in QUESTIONS])
    return sum(complete(p, needed) for p, (_, needed) in zip(found, QUESTIONS, strict=True))


def about(texts: list[str]) -> int:
    """A rule of thumb: four letters are about one piece of a word."""
    return math.ceil(sum(map(len, texts)) / len(texts) / 4)
