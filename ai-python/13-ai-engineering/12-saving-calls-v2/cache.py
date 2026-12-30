"""Not paying twice for the same question: a memory in a small database, which searches by meaning."""

import json
import sqlite3
import threading
import time
from collections.abc import Callable
from pathlib import Path

import numpy as np
from model import places, text

ASKED = {
    "hours": ["When are you open?", "What are your opening hours?", "From when to when can I visit you?", "At what time do you close?"],
    "extend": ["How can I extend a book?", "Can I keep my book longer?", "I need two more weeks for my book.", "How do I renew a loan?"],
    "return": [
        "How can I return a book?",
        "Where do I bring back my book?",
        "I have finished my book, where does it go?",
        "How do I give back a loan?",
    ],
    "card": ["How do I get a library card?", "What do I need to become a member?", "I would like to sign up.", "How can I join the library?"],
    "lost card": [
        "I lost my library card.",
        "My card is gone, what now?",
        "How do I replace a missing card?",
        "Somebody has stolen my library card.",
    ],
    "wifi": ["What is the wifi password?", "How do I get online here?", "Is there internet?", "Can I use the wifi?"],
}
ALL = [(q, want) for want, ways in ASKED.items() for q in ways]


class Shop:
    """Stands in for a paid model: knows every answer, takes a moment, and counts."""

    def __init__(self, pause: float = 0) -> None:
        self.calls, self.pause, self.meaning = 0, pause, dict(ALL)

    def __call__(self, question: str) -> str:
        self.calls += 1
        time.sleep(self.pause)
        return self.meaning[question]


class Cache:
    """Questions, places and answers in one file. It survives a restart, and several programs can share it."""

    def __init__(self, file: Path | str, model: Callable[[str], str], limit: float = 1.0, sure: Callable[[str, str], bool] | None = None) -> None:
        self.db = sqlite3.connect(file, check_same_thread=False)
        self.db.execute("create table if not exists answers (question text primary key, place blob, answer text)")
        self.model, self.limit, self.sure, self.lock, self.busy = model, limit, sure, threading.Lock(), {}

    def nearest(self, question: str) -> tuple[float, str, str] | None:
        """The most similar question that already has an answer."""
        rows = self.db.execute("select question, place, answer from answers").fetchall()
        if not rows:
            return None
        near = np.array([np.frombuffer(p) for _, p, _ in rows]) @ places([question])[0]
        i = int(near.argmax())
        return float(near[i]), rows[i][0], rows[i][2]

    def ask(self, question: str) -> str:
        with self.lock:
            known = self.db.execute("select answer from answers where question = ?", (question,)).fetchone()
            if known:
                return known[0]
            if self.limit < 1 and (n := self.nearest(question)) and n[0] >= self.limit and (self.sure is None or self.sure(question, n[1])):
                return n[2]
            waiting = self.busy.setdefault(question, threading.Lock())
        with waiting:  # if somebody is asking the same thing right now, wait for their answer
            with self.lock:
                known = self.db.execute("select answer from answers where question = ?", (question,)).fetchone()
            if known:
                return known[0]
            answer = self.model(question)
            with self.lock:
                self.db.execute("insert or replace into answers values (?, ?, ?)", (question, places([question])[0].tobytes(), answer))
                self.db.commit()
                self.busy.pop(question, None)
            return answer


def really_the_same(a: str, b: str) -> bool:
    """Has a small free model at home check whether the paid one can be spared."""
    form = {"type": "object", "properties": {"same": {"enum": ["yes", "no"]}}, "required": ["same"]}
    task = f"Two people ask at the counter of a library.\nFirst: {a}\nSecond: {b}\nWould both be satisfied with exactly the same answer?"
    return json.loads(text(task, "", 20, form))["same"] == "yes"


def day(limit: float, sure: Callable[[str, str], bool] | None = None) -> tuple[int, int]:
    """Everybody asks once, mixed up. How many calls were paid for, and how many answers are wrong?"""
    shop = Shop()
    c = Cache(":memory:", shop, limit, sure)
    order = np.random.default_rng(0).permutation(len(ALL))
    wrong = sum(c.ask(ALL[i][0]) != ALL[i][1] for i in order)
    return shop.calls, wrong


def crowd(file: Path | str, people: int = 20) -> int:
    """Twenty people ask the same thing at the same moment. How often is the model called?"""
    shop = Shop(0.05)
    c = Cache(file, shop)
    threads = [threading.Thread(target=c.ask, args=(ALL[0][0],)) for _ in range(people)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return shop.calls
