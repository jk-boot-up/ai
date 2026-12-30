"""The same task, solved in three ways: rules in the prompt, similar examples looked up, or a small network that is trained."""

import numpy as np
from model import ask, places
from sklearn.linear_model import LogisticRegression

LETTERS = {  # the trays of a post room have colours, and only the people in the house know what they stand for
    "blue": [
        "My parcel has not arrived.",
        "The package was left in the rain.",
        "The driver never rang the bell.",
        "When will my order be delivered?",
        "The tracking page shows nothing.",
        "It was brought to the wrong house.",
        "Two boxes were sent, only one came.",
        "Can you deliver in the evening?",
        "The parcel is still in another country.",
        "Please leave it with my neighbour.",
    ],
    "red": [
        "You charged me twice.",
        "The amount on the bill is too high.",
        "I need a copy of the invoice.",
        "Can I pay in three parts?",
        "My card was refused.",
        "The discount is missing on the bill.",
        "Please change the name on the invoice.",
        "I have already paid this.",
        "Why is there a fee of two euros?",
        "Which account should I send the money to?",
    ],
    "green": [
        "The shoes are too small, I will send them back.",
        "I would like my money back.",
        "How do I return the lamp?",
        "The colour does not suit me, can I exchange it?",
        "Please send me a return label.",
        "I changed my mind about the chair.",
        "Can I give it back without the box?",
        "I want a different size instead.",
        "The gift was not to her taste, so it goes back.",
        "How many days do I have to return it?",
    ],
    "yellow": [
        "Is the table made of real wood?",
        "Does the lamp work with a battery?",
        "How heavy is the sofa?",
        "Can the cups go into the dishwasher?",
        "Is this bag waterproof?",
        "Which size of sheet fits this bed?",
        "Do you have the chair in black?",
        "How loud is the fan?",
        "Is the paint safe for children?",
        "Does the clock have an alarm?",
    ],
    "white": [
        "I would like to work for you.",
        "Do you have a job for a student?",
        "Here is my application.",
        "Are you looking for drivers?",
        "I have ten years of experience in sales.",
        "Is the position in the store still free?",
        "Can I do an internship with you?",
        "What do you pay your staff?",
        "I am looking for a part-time job.",
        "When can I come for an interview?",
    ],
}
KNOWN = [(t, tray) for tray, ts in LETTERS.items() for t in ts[:6]]
NEW = [(t, tray) for tray, ts in LETTERS.items() for t in ts[6:]]
TRAYS = list(LETTERS)
RULES = {
    "blue": "delivery",
    "red": "bills and payments",
    "green": "returns and exchanges",
    "yellow": "questions about a product",
    "white": "jobs and applications",
}
FORM = {"type": "object", "properties": {"tray": {"enum": TRAYS}}, "required": ["tray"]}
START = "You sort letters into trays with colours. Answer with the tray."


def tray(talk: list[dict]) -> tuple[str, int]:
    a = ask(talk, 20, FORM)
    return next((t for t in TRAYS if t in a["message"]["content"]), ""), a["read"]


def without_help(letter: str) -> tuple[str, int]:
    return tray([{"role": "system", "content": START}, {"role": "user", "content": letter}])


def with_rules(letter: str, rules: dict[str, str] = RULES) -> tuple[str, int]:
    """Writes what each colour stands for in front of the letter."""
    return tray([{"role": "system", "content": f"{START}\n" + "\n".join(f"{c}: {w}" for c, w in rules.items())}, {"role": "user", "content": letter}])


def look_up(letter: str, n: int = 4, known: list[tuple[str, str]] = KNOWN) -> list[tuple[str, str]]:
    near = places([t for t, _ in known]) @ places([letter])[0]
    return [known[i] for i in near.argsort(kind="stable")[::-1][:n]]


def with_examples(letter: str, known: list[tuple[str, str]] = KNOWN) -> tuple[str, int]:
    """Looks for the most similar letters that have already been sorted, and shows them to the model."""
    talk = [{"role": "system", "content": START}]
    for t, c in reversed(look_up(letter, known=known)):
        talk += [{"role": "user", "content": t}, {"role": "assistant", "content": f'{{"tray": "{c}"}}'}]
    return tray([*talk, {"role": "user", "content": letter}])


class Trained:
    """A small layer on top of the finished map: 384 numbers in, five trays out. Only this layer is trained."""

    def __init__(self, known: list[tuple[str, str]] = KNOWN) -> None:
        self.layer = LogisticRegression(alpha=0.1, max_iter=1000).fit(places([t for t, _ in known]), [c for _, c in known])

    def __call__(self, letter: str) -> tuple[str, int]:
        return str(self.layer.predict(places([letter]))[0]), len(letter.split())


def exam(way, letters: list[tuple[str, str]] = NEW) -> tuple[int, float]:
    """How many are right, and how much is read for one letter?"""
    got = [way(t) for t, _ in letters]
    return sum(g == c for (g, _), (_, c) in zip(got, letters, strict=True)), float(np.mean([n for _, n in got]))
