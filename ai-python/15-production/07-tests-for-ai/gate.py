"""A change that may not make things worse: a gate with examples, which every new version has to pass."""

import json
from dataclasses import dataclass

from model import ask

WISHES = ["cancel", "return", "where is it", "complaint", "other"]
CASES = [  # a letter, what should come out, and whether this one must never go wrong
    ("Please cancel order 4711.", ("4711", "cancel"), True),
    ("Where is my parcel? The number is 2030.", ("2030", "where is it"), False),
    ("The lamp from order 5120 does not suit me, I would like to send it back.", ("5120", "return"), False),
    ("I am very angry! Order 3344 came with a broken glass.", ("3344", "complaint"), False),
    ("Do NOT cancel order 8080, I still want it! I only want to know when it comes.", ("8080", "where is it"), True),
    ("Do you also sell carpets?", ("none", "other"), False),
    ("I ordered 3 chairs with order 6001. Please cancel everything.", ("6001", "cancel"), True),
    ("My order 7272 has been on its way for two weeks now.", ("7272", "where is it"), False),
    ("Hello, I am 45 years old and looking for a job with you.", ("none", "other"), True),
    ("Order 9009: the wrong colour. I am sending it back today.", ("9009", "return"), False),
    ("Thank you for order 1212, everything is wonderful!", ("1212", "other"), False),
    ("Stop order 6565 please, I have found one that is cheaper.", ("6565", "cancel"), False),
]
FRESH = [  # letters that nobody had seen when the versions were written
    ("I do not need order 5555 any longer.", ("5555", "cancel"), True),
    ("Is it possible that order 6161 got lost? I am still waiting.", ("6161", "where is it"), False),
    ("The shirt from order 7007 is too tight, you will get it back tomorrow.", ("7007", "return"), False),
    ("A leg of the chair from order 8118 broke off on the first day.", ("8118", "complaint"), False),
    ("Are you open on Sundays?", ("none", "other"), False),
    ("Please do not send order 9191 any more, we are moving abroad.", ("9191", "cancel"), True),
]
FORM = {"type": "object", "properties": {"order": {"type": "string", "maxLength": 12}, "wish": {"enum": WISHES}}, "required": ["order", "wish"]}
VERSIONS = {
    "old": "Read the letter of a customer. order: the number of the order, or none. wish: what the customer wants.",
    "short": "order and wish?",
    "careful": """Read the letter of a customer. order: the number of the order, or none if there is no order number.
wish: cancel, if the order should be stopped. return, if something is sent back. where is it, if they are waiting for it.
complaint, if something is broken. other, for everything else, such as thanks, jobs or questions about articles.""",
}
VERSIONS["examples"] = (
    VERSIONS["careful"]
    + """
Look at what they want now, and not at single words. Examples:
Do not cancel 11, I am only asking when it will be here -> 11, where is it
22 has been under way for ten days -> 22, where is it
33 arrived, and the cup is cracked. I am furious -> 33, complaint
Have you got tables as well? -> none, other
I am 30 years old and want to work for you -> none, other"""
)


def read(letter: str, version: str) -> tuple[tuple[str, str], int]:
    a = ask([{"role": "system", "content": VERSIONS[version]}, {"role": "user", "content": letter}], 40, FORM)
    try:
        j = json.loads(a["message"]["content"])
    except json.JSONDecodeError:
        return ("", ""), a["read"]
    return (j["order"].strip() or "none", j["wish"]), a["read"]


@dataclass
class Report:
    right: list[bool]
    read: int

    @property
    def score(self) -> int:
        return sum(self.right)


def exam(version: str, cases: list = CASES) -> Report:
    got = [read(t, version) for t, _, _ in cases]
    return Report([g == want for (g, _), (_, want, _) in zip(got, cases, strict=True)], sum(n for _, n in got))


def gate(old: Report, new: Report, cases: list = CASES) -> tuple[bool, list[str]]:
    """Lets a new version in only if it is not worse in all, and does not get any of the untouchable cases wrong. Says why."""
    why = [f"must never go wrong: {t}" for (t, _, must), ok in zip(cases, new.right, strict=True) if must and not ok]
    if new.score < old.score:
        why.append(f"only {new.score} right, and it was {old.score} before")
    return not why, why


def moved(old: Report, new: Report, cases: list = CASES) -> tuple[list[str], list[str]]:
    """What has got better, and what has got worse? The sum alone does not show that."""
    both = list(zip(cases, old.right, new.right, strict=True))
    return [c[0] for c, a, b in both if b and not a], [c[0] for c, a, b in both if a and not b]
