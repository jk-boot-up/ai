"""An assistant that remembers last week: a real model writes the notes, a database keeps them, and a search by meaning finds them again."""

import json
import sqlite3
from pathlib import Path

import numpy as np
from model import places, text

MONDAY = [
    "I can't stand coriander, it tastes like soap to me.",
    "The bus was so full this morning.",
    "My daughter Ida starts school in September.",
    "We have just bought a small house in Bergen.",
    "I'm so tired today.",
    "I go swimming every Thursday evening.",
    "Have you heard the thunder?",
    "My knee has been hurting since the marathon.",
    "Actually, I would rather have tea than coffee.",
]
WORTH = [True, False, True, True, False, True, False, True, True]
QUESTIONS = [
    ("Which herb should I leave out when I cook for this person?", ["coriander"]),
    ("What is the name of the child?", ["ida"]),
    ("Where is the house?", ["bergen"]),
    ("Which evening is not free?", ["thursday"]),
    ("Would a long run be a good idea?", ["knee", "no"]),
    ("What can I offer them to drink?", ["tea"]),
]
TOPICS = {
    "home": "where the guest lives",
    "family": "names and events in the family, and pets",
    "taste": "what the guest likes or dislikes to eat and drink",
    "habit": "what the guest does every week",
    "health": "illnesses, injuries, allergies",
    "nothing": "the weather, traffic, a mood of today, small talk",
}
ONLY_ONE = {"home"}  # there can be only one of these at a time, so a new one replaces the old one
FORM = {"type": "object", "properties": {"topic": {"enum": list(TOPICS)}}, "required": ["topic"]}


def take_note(sentence: str) -> tuple[str, str] | None:
    """Has the model choose a drawer. The words of the guest stay as they are, and what belongs to nothing is not kept."""
    rules = "You keep a file about a guest. Which topic does a sentence belong to?\n" + "\n".join(f"{k}: {v}" for k, v in TOPICS.items())
    topic = json.loads(text(f'The guest says: "{sentence}"', rules, 20, FORM))["topic"]
    return None if topic == "nothing" else (topic, sentence)


class Memory:
    """Notes with their places on the map of meanings, in a small database that survives a restart."""

    def __init__(self, file: Path | str) -> None:
        self.db = sqlite3.connect(file)
        self.db.execute("create table if not exists notes (id integer primary key, day text, topic text, note text, place blob)")

    def add(self, topic: str, note: str, day: str) -> list[str]:
        """Writes a note into its drawer. Returns the notes that are no longer true because of it."""
        old = self.db.execute("select note from notes where topic = ?", (topic,)).fetchall() if topic in ONLY_ONE else []
        if old:
            self.db.execute("delete from notes where topic = ?", (topic,))
        self.db.execute("insert into notes (day, topic, note, place) values (?, ?, ?, ?)", (day, topic, note, places([note])[0].tobytes()))
        self.db.commit()
        return [n for (n,) in old]

    def hear(self, sentence: str, day: str) -> list[str]:
        """Listens to a sentence, and keeps it if it is worth it."""
        note = take_note(sentence)
        return self.add(*note, day) if note else []

    def all(self) -> list[tuple[str, str]]:
        return self.db.execute("select topic, note from notes order by id").fetchall()

    def search(self, question: str, n: int = 3) -> list[tuple[float, int, str]]:
        """The notes that fit the question best."""
        rows = self.db.execute("select id, note, place from notes order by id").fetchall()
        if not rows:
            return []
        near = np.array([np.frombuffer(p) for _, _, p in rows]) @ places([question])[0]
        return [(float(near[i]), rows[i][0], rows[i][1]) for i in near.argsort(kind="stable")[::-1][:n]]


def answer(question: str, notes: list[str]) -> str:
    papers = "\n".join(notes) or "nothing"
    return text(
        f"What the guest has told you:\n{papers}\n\nQuestion: {question}",
        "Answer in one short sentence. Use only the notes. If they do not say it, answer: I do not know.",
        50,
    )


def score(memory: Memory, n: int = 3) -> int:
    got = [(answer(q, [t for _, _, t in memory.search(q, n)]).lower(), want) for q, want in QUESTIONS]
    return sum(any(w in a.split("i do not know")[0] for w in want) for a, want in got)
