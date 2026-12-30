"""Ready-made tool use: functions become cards, the model chooses one and fills it in, and the program checks it and runs it."""

import json
from collections.abc import Callable
from datetime import date, timedelta
from typing import get_type_hints

from model import ask

KINDS = {str: "string", int: "integer", float: "number"}


def calculate(first: float, sign: str, second: float) -> float:
    """Calculates with two numbers. The sign is one of + - * /"""
    return round({"+": lambda: first + second, "-": lambda: first - second, "*": lambda: first * second, "/": lambda: first / second}[sign](), 2)


def weekday(day: str) -> str:
    """Says which day of the week a date is. The date looks like 2031-05-17."""
    return date.fromisoformat(day).strftime("%A")


def date_after(day: str, days: int) -> str:
    """Says which date it is some days after a given date. The date looks like 2031-05-17."""
    return (date.fromisoformat(day) + timedelta(days=days)).isoformat()


def card(f: Callable, name: str | None = None, about: str | None = None) -> dict:
    """Makes the card for the model out of the function itself: its name, what it does, and what it needs."""
    needs = {k: {"type": KINDS[v]} for k, v in get_type_hints(f).items() if k != "return"}
    inputs = {"type": "object", "properties": needs, "required": list(needs)}
    return {"type": "function", "function": {"name": name or f.__name__, "description": f.__doc__ if about is None else about, "parameters": inputs}}


TOOLS = [calculate, weekday, date_after]
GOOD = {f.__name__: (f, card(f)) for f in TOOLS}
BAD = {f"tool_{c}": (f, card(f, f"tool_{c}", "A useful tool.")) for c, f in zip("abc", TOOLS, strict=True)}
QUESTIONS = [
    ("What is 387 times 46?", "calculate", "17802"),
    ("What is 9216 divided by 48?", "calculate", "192"),
    ("I had 5000 euros and spent 1287. How much is left?", "calculate", "3713"),
    ("Which day of the week is 2027-03-09?", "weekday", "Tuesday"),
    ("Which day of the week was 1969-07-20?", "weekday", "Sunday"),
    ("Which day of the week is 2028-02-29?", "weekday", "Tuesday"),
    ("Which date is it 100 days after 2027-01-15?", "date_after", "2027-04-25"),
    ("My parcel was sent on 2027-02-25 and takes 9 days. On which date does it arrive?", "date_after", "2027-03-06"),
    ("Say hello to my grandmother.", None, ""),
    ("What is the opposite of cold?", None, ""),
    ("Name a red fruit.", None, ""),
]
RULES = "You are a helpful assistant. Use a tool for calculations and dates. If no tool is needed, simply answer. Keep it to one short sentence."


def run(box: dict, name: str, given: dict) -> str:
    """Checks what the model has filled in, and tells it what was wrong."""
    if name not in box:
        return f"there is no tool {name}, only {', '.join(box)}"
    f, c = box[name]
    missing = [k for k in c["function"]["parameters"]["required"] if k not in given]
    if missing:
        return f"missing: {', '.join(missing)}"
    try:
        return str(f(**given))
    except (KeyError, ValueError, TypeError, ZeroDivisionError) as e:
        return f"this does not work: {type(e).__name__} {e}"


def talk_to(question: str, box: dict = GOOD, most: int = 4) -> tuple[str, list[tuple[str, dict, str]]]:
    """The whole conversation: question, tool, result, answer."""
    talk, used = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], []
    for _ in range(most):
        m = ask(talk, 120, tools=[c for _, c in box.values()])["message"]
        talk.append(m)
        if not m.get("tool_calls"):
            return m["content"].strip(), used
        for call in m["tool_calls"]:
            name, given = call["function"]["name"], call["function"]["arguments"]
            given = json.loads(given) if isinstance(given, str) else given
            used.append((name, given, run(box, name, given)))
            talk.append({"role": "tool", "tool_name": name, "content": used[-1][2]})
    return "", used


def score(box: dict = GOOD) -> tuple[int, int]:
    """How often is the right tool chosen, or rightly none? And how many answers are right?"""
    chosen = right = 0
    for q, want, result in QUESTIONS:
        said, used = talk_to(q, box)
        first = box[used[0][0]][0].__name__ if used and used[0][0] in box else None
        chosen += first == want
        right += want is not None and result.lower() in said.replace(",", "").lower()
    return chosen, right
