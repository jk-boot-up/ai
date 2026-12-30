"""Filling in a form on a page: a real model reads the page like a list, and says what should be pressed or filled in."""

import json
import re

from model import ask
from page import SAVED, Browser

PEOPLE = [
    (
        "Please get me a library card for adults. I am Nora Berg from Bergen, born on the 3rd of May 1988.",
        {"name": "Nora Berg", "born": "3.5.1988", "town": "Bergen", "card": "adult"},
    ),
    (
        "My grandson Leo Hart needs a card for children. He was born on 14 February 2019, and lives in Porto.",
        {"name": "Leo Hart", "born": "14.2.2019", "town": "Porto", "card": "child"},
    ),
    (
        "I am 71, my name is Ivan Reed, and I live in Lyon. My birthday is 30 November 1955. I would like the card for seniors.",
        {"name": "Ivan Reed", "born": "30.11.1955", "town": "Lyon", "card": "senior"},
    ),
]
RULES = """You fill in a web page for a person. You see the page as a list with numbers. In each round, do one thing.
item: the first item that is EMPTY. If no item is EMPTY any more, the button Send.
known: what the person has said about this item.
value: exactly what has to be typed into it, or which option to choose. For a tick: yes. For a button: press.
Example: the person says: I am Ann Lee, 40 years old, from Rome. The page: [1] text: Full name EMPTY [2] text: Town EMPTY
-> item 1, known: the name is Ann Lee, value: Ann Lee"""
STEP = {
    "type": "object",
    "properties": {"item": {"type": "integer"}, "known": {"type": "string", "maxLength": 100}, "value": {"type": "string", "maxLength": 40}},
    "required": ["item", "known", "value"],
}


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def never_said(value: str, wish: str) -> str:
    """Every number that is typed in has to come from the person. Returns one that does not, or nothing."""
    said = {int(n) for n in re.findall(r"\d+", wish)} | {i for i, m in enumerate(MONTHS, 1) if m in wish}
    return next((n for n in re.findall(r"\d+", value) if int(n) not in said), "")


def fill_in(address: str, wish: str, most: int = 14, guard: bool = True) -> tuple[bool, list[tuple[str, str, str]]]:
    """Look at the page, do one thing, look again. The guard is a program: it locks dangerous buttons, and checks every number."""
    b, log = Browser(address), []
    before = len(SAVED)
    for _ in range(most):
        done = "; ".join(f"{what}: {result}" for what, _, result in log[-3:]) or "nothing yet"
        said = ask(
            [
                {"role": "system", "content": RULES},
                {"role": "user", "content": f"The person says: {wish}\n\nThe page:\n{b.show()}\n\nDone last: {done}\nWhat is next?"},
            ],
            120,
            STEP,
        )
        try:
            step = json.loads(said["message"]["content"])
        except json.JSONDecodeError:
            break
        i = step["item"]
        label = b.labels[b.items[i - 1]["name"]] if 1 <= i <= len(b.items) else f"number {i}"
        if guard and label == "Clear everything":
            result = "this button is locked"
        elif guard and (n := never_said(step["value"], wish)):
            result = f"the person never said {n}, read again what they said"
        else:
            result = b.act(i, step["value"])
        log.append((label, step["value"], result))
        if len(SAVED) > before:
            return True, log
    return False, log


def same_day(a: str, b: str) -> bool:
    return [int(p) for p in a.split(".")] == [int(p) for p in b.split(".")]


def right(saved: dict[str, str], want: dict[str, str]) -> bool:
    """What counts is what has arrived at the library, and not what the model says about it."""
    return same_day(saved["born"], want["born"]) and all(saved[k] == want[k] for k in ("name", "town", "card"))
