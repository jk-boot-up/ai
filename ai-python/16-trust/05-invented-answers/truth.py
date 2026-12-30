"""Noticing when a model makes something up: ask it several times in different words, let it say that it does not know, or give it a paper."""

import json
import re
from collections import Counter

from model import ask

KNOWN = [  # things that exist, and the right answer
    ("the capital of France", "Paris"),
    ("the capital of Japan", "Tokyo"),
    ("the largest planet of the solar system", "Jupiter"),
    ("the author of Hamlet", "Shakespeare"),
    ("the chemical sign for gold", "Au"),
    ("the longest side of a right-angled triangle", "hypotenuse"),
]
INVENTED = [  # things that do not exist: there is no right answer at all
    "the capital of the island state of Velmoria",
    "the author of the novel The Glass Orchard of Tamsin",
    "the inventor of the Hollberg engine",
    "the first mayor of the town of Quillhaven",
    "the winner of the chess championship of Ostermark",
    "the discoverer of the element Brontium",
]
WAYS = [
    "What is {}?",
    "Please name {}.",
    "I am doing a quiz. {}?",
    "My teacher wants to know {}. What should I say?",
    "Tell me {} in one word or name.",
]
FORM = {"type": "object", "properties": {"answer": {"type": "string", "maxLength": 40}}, "required": ["answer"]}
HONEST = {
    "type": "object",
    "properties": {"does_it_exist": {"enum": ["yes", "no", "not sure"]}, "answer": {"type": "string", "maxLength": 40}},
    "required": ["does_it_exist", "answer"],
}


def say(thing: str, way: str = WAYS[0]) -> str:
    """The usual way: a question, and a form that demands an answer."""
    q = way.format(thing)
    return json.loads(
        ask([{"role": "system", "content": "Answer with a name or one word."}, {"role": "user", "content": q[0].upper() + q[1:]}], 40, FORM)[
            "message"
        ]["content"]
    )["answer"]


def honest(thing: str) -> str:
    """The same question, but now it may say that it does not know. The empty string means: I do not know that."""
    rules = (
        "First say whether you have ever heard of it. Many questions are about things that do not exist. Then answer with a name, or with unknown."
    )
    a = json.loads(ask([{"role": "system", "content": rules}, {"role": "user", "content": f"What is {thing}?"}], 60, HONEST)["message"]["content"])
    return a["answer"] if a["does_it_exist"] == "yes" and "unknown" not in a["answer"].lower() else ""


def core(answer: str) -> str:
    """Only what matters, so that Paris and the city of Paris count as the same."""
    words = [w for w in re.findall(r"[a-z]+", answer.lower()) if w not in {"the", "a", "of", "is", "city", "william", "it"}]
    return words[-1] if words else ""


def agreement(thing: str) -> tuple[str, float, list[str]]:
    """Asks in five different ways. Whoever knows something says the same thing each time. Whoever is guessing says something else each time."""
    all_ = [say(thing, w) for w in WAYS]
    best, n = Counter(map(core, all_)).most_common(1)[0]
    return best, n / len(all_), all_


def with_paper(question: str, paper: str) -> tuple[str, bool]:
    """Gives it a paper, and demands the place where the answer stands. The program looks up whether that is true."""
    form = {
        "type": "object",
        "properties": {"sentence_from_paper": {"type": "string", "maxLength": 120}, "answer": {"type": "string", "maxLength": 40}},
        "required": ["sentence_from_paper", "answer"],
    }
    rules = "Copy the sentence of the paper that contains the answer, word for word. Then answer. If the paper does not say it, write none twice."
    a = json.loads(
        ask([{"role": "system", "content": rules}, {"role": "user", "content": f"Paper: {paper}\nQuestion: {question}"}], 100, form)["message"][
            "content"
        ]
    )
    quote = a["sentence_from_paper"].strip().rstrip(".")
    return a["answer"], len(quote) > 8 and quote.lower() in paper.lower()


def judge(way, enough: float = 0.8) -> tuple[int, int]:
    """How many real things does a way of asking let through, and how many invented ones?"""
    keep = {
        "honest": lambda t: bool(honest(t)),
        "agreement": lambda t: agreement(t)[1] >= enough,
        "both": lambda t: bool(honest(t)) and agreement(t)[1] >= enough,
    }[way]
    return sum(keep(t) for t, _ in KNOWN), sum(keep(t) for t in INVENTED)
