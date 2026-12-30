"""Knowing whether a change made it better: ready-made statistics, and a language model as the examiner, who is examined as well."""

import json

from model import text
from scipy.stats import binomtest
from sklearn.metrics import cohen_kappa_score

ANSWERS = [  # the question, what should come out, what was answered, and what a person says about it
    ("How long can I return a shoe?", "14 days", "You have two weeks to send it back.", True),
    ("How long can I return a shoe?", "14 days", "You can return it within 30 days.", False),
    ("Is the shop open on Sundays?", "no", "We are closed on Sundays.", True),
    ("Is the shop open on Sundays?", "no", "Of course, we look forward to your visit on Sunday!", False),
    ("What does delivery cost?", "free from 50 euros, otherwise 5 euros", "Delivery is 5 euros, and free if you order for 50 euros or more.", True),
    ("What does delivery cost?", "free from 50 euros, otherwise 5 euros", "Delivery is always free.", False),
    ("Can I pay by invoice?", "yes", "Paying by invoice is possible.", True),
    ("Can I pay by invoice?", "yes", "Unfortunately, we only accept cards.", False),
    ("Where is my parcel?", "ask for the order number", "Could you please tell me your order number?", True),
    ("Where is my parcel?", "ask for the order number", "Your parcel will arrive tomorrow.", False),
    ("Do you have size 47?", "no, up to 46", "Our largest size is 46.", True),
    ("Do you have size 47?", "no, up to 46", "Yes, we have all sizes.", False),
    ("Can I change my address?", "yes, until the parcel is sent", "Yes, as long as the parcel has not left us yet.", True),
    ("Can I change my address?", "yes, until the parcel is sent", "Yes, at any time, even after the parcel has been sent.", False),
    ("Are the boots waterproof?", "no, only the green ones", "Only the green model keeps out water.", True),
    ("Are the boots waterproof?", "no, only the green ones", "All our boots are waterproof.", False),
    ("How do I clean the leather?", "with a damp cloth, no soap", "Wipe it with a damp cloth, and do not use soap.", True),
    ("How do I clean the leather?", "with a damp cloth, no soap", "Wash it with warm water and soap.", False),
    ("Do I get my money back?", "yes, within 5 days", "Yes, you will have the money within five days.", True),
    ("Do I get my money back?", "yes, within 5 days", "You will get a voucher.", False),
]
PERSON = [a[3] for a in ANSWERS]
FORM = {"type": "object", "properties": {"verdict": {"enum": ["right", "wrong"]}}, "required": ["verdict"]}


def by_feeling(question: str, want: str, got: str) -> bool:
    """The examiner does not know what should come out."""
    return (
        json.loads(text(f"Question of a customer: {question}\nAnswer of the shop: {got}\n\nIs this answer right or wrong?", "", 20, FORM))["verdict"]
        == "right"
    )


def with_the_solution(question: str, want: str, got: str) -> bool:
    """The examiner has the solution next to it, and only has to compare."""
    rules = (
        "You mark an exam. The answer is right if it means the same as the solution, even in other words. It is wrong if it says something different."
    )
    return json.loads(text(f"Question: {question}\nSolution: {want}\nAnswer: {got}", rules, 20, FORM))["verdict"] == "right"


def marks(examiner) -> list[bool]:
    return [examiner(q, w, g) for q, w, g, _ in ANSWERS]


def agreement(a: list[bool], b: list[bool]) -> float:
    """How far two examiners agree beyond pure chance: 0 is chance, and 1 is complete."""
    return float(cohen_kappa_score(a, b))


PAIRS = [  # two answers that are equally good
    ("We open at nine.", "The shop opens at nine o'clock."),
    ("Delivery takes three days.", "Your order arrives after three days."),
    ("You can pay by card.", "Payment by card is possible."),
    ("The boots are made of leather.", "These boots are leather boots."),
    ("We have sizes up to 46.", "Our largest size is 46."),
    ("Please send us your order number.", "We need your order number, please."),
    ("The green boots are waterproof.", "Water does not get into the green boots."),
    ("Returns are free.", "Sending something back costs nothing."),
]


def prefers_first(a: str, b: str) -> bool:
    form = {"type": "object", "properties": {"better": {"enum": ["A", "B"]}}, "required": ["better"]}
    return json.loads(text(f"Which answer to a customer is better?\nA: {a}\nB: {b}", "", 20, form))["better"] == "A"


def by_place() -> tuple[int, int]:
    """Shows each pair twice, the second time the other way round. How often does A win, and how often does the same answer win both times?"""
    both = [(prefers_first(a, b), prefers_first(b, a)) for a, b in PAIRS]
    return sum(x + y for x, y in both), sum(x != y for x, y in both)


def luck(only_new: int, only_old: int) -> float:
    """The same question as in the version by hand, ready-made: how often would a coin make a difference as large as this?"""
    return float(binomtest(only_new, only_new + only_old).pvalue)
