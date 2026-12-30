"""Not paying twice for the same question: three memories in front of a model."""

import re
from collections import OrderedDict

import numpy as np

ASKED = {     # what people want to know at a library, and how they put it
    "hours": ["when are you open", "what are your opening hours", "when do you open today", "opening hours please"],
    "extend": ["how can i extend a book", "how do i extend a book", "can i keep my book longer", "i want to extend my book"],
    "return": ["how can i return a book", "how do i return a book", "where do i bring back my book", "i want to return my book"],
    "card": ["how do i get a card", "how can i get a card", "what do i need for a new card", "i want to get a card"],
    "lost card": ["how do i replace a lost card", "i lost my card", "my card is lost what now", "what if i lost my card"],
    "fee": ["how much is the late fee", "what is the late fee", "what does it cost if i am late", "how high is the late fee"],
    "wifi": ["what is the wifi password", "is there wifi", "how do i use the wifi", "do you have wifi"],
    "print": ["can i print here", "where can i print", "how do i print something", "is there a printer"],
    "parking": ["where can i park", "is there parking", "can i park here", "do you have parking"],
    "children": ["is there a corner for children", "do you have books for children", "can i bring my children", "what do you have for children"],
}
MEANING = {q: want for want, ways in ASKED.items() for q in ways}


def tidy(question: str) -> str:
    """Capitals, signs and double spaces do not change a question."""
    return " ".join(re.findall(r"[a-z0-9]+", question.lower()))


class Model:
    """Stands in for a paid model: it always understands, but each call costs something."""

    def __init__(self) -> None:
        self.calls, self.hours = 0, "nine to six"

    def ask(self, question: str) -> str:
        self.calls += 1
        want = MEANING[tidy(question)]
        return f"hours: {self.hours}" if want == "hours" else want


def day(n: int = 1000, seed: int = 0) -> list[str]:
    """A day at the counter. A few questions are asked all the time, and each person writes a little differently."""
    rng, wants = np.random.default_rng(seed), list(ASKED)
    often = 1 / np.arange(1, len(wants) + 1)
    out = []
    for w in rng.choice(len(wants), n, p=often / often.sum()):
        q = ASKED[wants[w]][rng.integers(4)]
        q = [q, q.capitalize(), q.capitalize() + "?", q + " ?", q.upper(), q + "??"][rng.integers(6)]
        out.append(q)
    return out


class Memory:
    """Remembers answers. The oldest unused one has to go when there is no more room, and after `keep` questions, an answer is too old."""

    def __init__(self, model: Model, key=str, room: int = 1000, keep: int | None = None) -> None:
        self.model, self.key, self.room, self.keep = model, key, room, keep
        self.known: OrderedDict[str, tuple[str, int]] = OrderedDict()
        self.now = 0

    def find(self, key: str) -> str | None:
        return key if key in self.known else None

    def ask(self, question: str) -> str:
        self.now += 1
        key = self.key(question)
        old = self.find(key)
        if old is not None:
            answer, when = self.known[old]
            if self.keep is None or self.now - when <= self.keep:
                self.known.move_to_end(old)
                return answer
            del self.known[old]
        answer = self.model.ask(question)
        self.known[key] = (answer, self.now)
        if len(self.known) > self.room:
            self.known.popitem(last=False)
        return answer


def alike(a: str, b: str) -> float:
    """How many of their words do two questions share? From zero to one."""
    x, y = set(a.split()), set(b.split())
    return len(x & y) / len(x | y)


class Similar(Memory):
    """Also takes the answer to a similar question. If it is not strict enough, that goes wrong."""

    def __init__(self, model: Model, limit: float, **more) -> None:
        super().__init__(model, tidy, **more)
        self.limit = limit

    def find(self, key: str) -> str | None:
        best = max(self.known, key=lambda k: alike(k, key), default=None)
        return best if best is not None and alike(best, key) >= self.limit else None


def wrong(memory: Memory, questions: list[str]) -> int:
    """Asks everything. How many answers belong to a different question?"""
    return sum(memory.ask(q).split(":")[0] != MEANING[tidy(q)] for q in questions)


def price(questions: int, beginning: int, own: int, remembered: bool, share: float = 0.1) -> float:
    """The words that are paid for, if every question carries the same long beginning. Once remembered, it costs a tenth."""
    return questions * own + (beginning + (questions - 1) * beginning * share if remembered else questions * beginning)
