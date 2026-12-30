"""A help desk for a company: it splits its papers, finds the right piece, answers with proof, takes an exam, and serves visitors over the network."""

import json
import re
from collections import Counter
from math import log
from pathlib import Path

import numpy as np
from fastapi import FastAPI
from model import ask, places
from pydantic import BaseModel, Field

PAPERS = json.loads((Path(__file__).parent / "papers.json").read_text())  # as they lie around everywhere in a small bicycle company
EXAM = [  # a question, the paper in which the answer stands, and what has to be in the answer; None: nobody has written that down
    ("How many days of holiday do I get?", "Holidays", "28"),
    ("Can I take old holidays into the new year?", "Holidays", "5"),
    ("How often may I stay at home to work?", "Working from home", "2"),
    ("On which day is everybody in the office?", "Working from home", "Tuesday"),
    ("When do I need a doctor's note?", "Illness", "3"),
    ("How expensive may my hotel be?", "Travel", "120"),
    ("What does E47 mean?", "Company bicycle", "cold"),
    ("I have forgotten my password. Who can help?", "Computers", "Okoro"),
    ("What is my salary next year?", None, ""),
    ("Is there a car park for guests?", None, ""),
    ("Which dentist is good?", None, ""),
]
FORM = {
    "type": "object",
    "properties": {"sentence": {"type": "string", "maxLength": 200}, "answer": {"type": "string", "maxLength": 160}},
    "required": ["sentence", "answer"],
}
RULES = """You are the help desk of a company. Answer the question of an employee, but only with the pieces of paper below.
sentence: copy the one sentence that contains the answer, word for word. If no sentence contains the answer, write none.
answer: one short, friendly sentence. If the papers do not say it, write that you do not know."""
SORRY = "I could not find that in our papers. Please ask Ms Falk in the office."


def words(text: str) -> list[str]:
    return [
        w.rstrip("s")
        for w in re.findall(r"[a-z0-9]+", text.lower())
        if len(w) > 2 and w not in {"the", "and", "for", "what", "how", "may", "can", "does", "with", "have"}
    ]


class Desk:
    """Everything together: the pieces, the search, the answer with its proof, and a memory for questions that have been asked before."""

    def __init__(self, papers: dict[str, str] = PAPERS, by: tuple[str, ...] = ("words", "meaning")) -> None:
        self.by, self.memory, self.calls = by, {}, 0
        self.pieces = [
            (title, " ".join(two)) for title, text in papers.items() for s in [re.split(r"(?<=\.) ", text)] for two in zip(s, s[1:], strict=False)
        ]
        self.bags = [Counter(words(f"{t} {p}")) for t, p in self.pieces]
        self.rare = {w: log(1 + len(self.bags) / sum(w in b for b in self.bags)) for b in self.bags for w in b}
        self.map = places([f"{t}: {p}" for t, p in self.pieces])

    def find(self, question: str, n: int = 3) -> list[tuple[str, str]]:
        """Two searches, one for equal words and one for a similar meaning. Whoever is far ahead in one of the two lists gets many points."""
        lists = {
            "words": np.array([sum(self.rare[w] for w in words(question) if w in b) for b in self.bags]),
            "meaning": self.map @ places([question])[0],
        }
        points = np.zeros(len(self.pieces))
        for name in self.by:
            for place, i in enumerate(np.argsort(-lists[name], kind="stable")):
                points[i] += 1 / (5 + place) * (lists[name][i] > 0)
        return [self.pieces[i] for i in np.argsort(-points, kind="stable")[:n]]

    def answer(self, question: str) -> dict:
        """Searches, lets the model write, and then looks up whether the copied sentence is really there. Without proof, there is no answer."""
        key = " ".join(words(question))
        if key in self.memory:
            return self.memory[key] | {"remembered": True}
        found = self.find(question)
        self.calls += 1
        said = ask(
            [{"role": "system", "content": RULES + "\n\n" + "\n".join(f"[{t}] {p}" for t, p in found)}, {"role": "user", "content": question}],
            160,
            FORM,
        )
        try:
            a = json.loads(said["message"]["content"])
        except json.JSONDecodeError:
            a = {"sentence": "", "answer": ""}
        proof = a["sentence"].strip().rstrip(".").lower()
        source = next((t for t, p in found if len(proof) > 12 and proof in p.lower()), None)
        self.memory[key] = {"answer": a["answer"] if source else SORRY, "source": source, "proof": a["sentence"] if source else None}
        return self.memory[key] | {"remembered": False}


def exam(desk: Desk) -> dict[str, int]:
    """Three marks: was the right paper found, was the answer right, and did it keep quiet when nobody could know the answer?"""
    known = [(q, p, a) for q, p, a in EXAM if p]
    return {
        "found": sum(p in [t for t, _ in desk.find(q)] for q, p, _ in known),
        "right": sum(a.lower() in desk.answer(q)["answer"].lower() and desk.answer(q)["source"] == p for q, p, a in known),
        "quiet": sum(desk.answer(q)["source"] is None for q, p, _ in EXAM if not p),
    }


class Question(BaseModel):
    text: str = Field(min_length=3, max_length=300)


def service(desk: Desk) -> FastAPI:
    """The desk as a service, so that every program in the company can ask it."""
    app = FastAPI(title="Help desk")

    @app.post("/ask")
    def ask_(q: Question) -> dict:
        return desk.answer(q.text)

    @app.get("/health")
    def health() -> dict:
        return {"pieces": len(desk.pieces), "answered": len(desk.memory)}

    return app
