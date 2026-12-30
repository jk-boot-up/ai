"""Think, act, look at the result: a real model works in a small shop, and has to find out everything with its tools."""

import json
import re

from model import ask

SHOP = {
    "A10": ("floor lamp", 49.0, 3),
    "A11": ("desk lamp", 25.0, 0),
    "A12": ("bedside lamp", 19.5, 8),
    "B20": ("round table", 120.0, 2),
    "B21": ("folding table", 60.0, 5),
    "C30": ("wooden chair", 45.0, 12),
    "C31": ("garden chair", 30.0, 0),
    "D40": ("wool blanket", 35.0, 6),
}


def find(word: str) -> str:
    """Finds articles by a word such as lamp, and gives their numbers."""
    hits = [f"{k} {v[0]}" for k, v in SHOP.items() if word.lower().rstrip("s") in v[0]]
    return ", ".join(hits) or f"nothing found for {word}, try a single word such as lamp or table"


def details(number: str) -> str:
    """Gives the price and the stock of an article. Needs its number, such as A10."""
    if number not in SHOP:
        return f"there is no article {number}. Use find first, to get the number."
    name, price, stock = SHOP[number]
    return f"{name}: {price:g} euros, {stock} in stock"


def calculate(task: str) -> str:
    """Calculates something like 3 * 49 + 5"""
    if not re.fullmatch(r"[\d\s.+*/()-]{1,60}", task) or "**" in task:
        return "write it like 3 * 49 + 5"
    try:
        return f"{round(eval(task, {'__builtins__': {}}), 2):g}"  # safe here: only digits and + - * / ( ) get this far
    except SyntaxError, ZeroDivisionError, TypeError:
        return "write it like 3 * 49 + 5"


def answer(sentence: str) -> str:
    """Gives the finished answer to the customer, in one short sentence. Use it at the very end."""
    return sentence


TOOLS = {f.__name__: f for f in (find, details, calculate, answer)}
NEEDS = {"find": "word", "details": "number", "calculate": "task", "answer": "sentence"}
RULES = """You work in a small shop, and answer questions of customers. You know nothing about the articles, so find out everything with the tools.
Use one tool, look at the result, and then decide what to do next. When you know everything, use the tool answer. The tools:
""" + "\n".join(f"{n}: {f.__doc__}" for n, f in TOOLS.items())
STEP = {
    "type": "object",
    "properties": {"thought": {"type": "string"}, "tool": {"enum": list(TOOLS)}, "input": {"type": "string"}},
    "required": ["thought", "tool", "input"],
}
CARDS = [
    {
        "type": "function",
        "function": {
            "name": n,
            "description": f.__doc__,
            "parameters": {"type": "object", "properties": {NEEDS[n]: {"type": "string"}}, "required": [NEEDS[n]]},
        },
    }
    for n, f in TOOLS.items()
]
TASKS = [
    ("What does the wool blanket cost?", ["35"]),
    ("How many wooden chairs do you have in stock?", ["12"]),
    ("What do 3 floor lamps cost together?", ["147"]),
    ("Which lamp is the cheapest?", ["bedside", "19.5"]),
    ("I want 6 wooden chairs and one folding table. What does that cost together?", ["330"]),
    ("Do you have the garden chair in stock?", ["no", "not", "0", "out of"]),
    ("Is the round table or the folding table cheaper?", ["folding"]),
    ("What do 2 desk lamps and 1 wool blanket cost together?", ["85"]),
]


def only_talks(task: str) -> str | None:
    """Leaves it to the model whether it uses a tool. Returns what it says if it does not use any."""
    m = ask([{"role": "system", "content": RULES}, {"role": "user", "content": task}], 200, tools=CARDS)["message"]
    return None if m.get("tool_calls") else m["content"].strip()


def work(task: str, most: int = 12) -> tuple[str, list[tuple[str, str, str, str]]]:
    """The loop. Each round is a form with three fields: a thought, a tool, and what goes into it. So nobody can only talk."""
    talk, log = [{"role": "system", "content": RULES}, {"role": "user", "content": task}], []
    for _ in range(most):
        said = ask(talk, 200, STEP)["message"]["content"]
        try:
            step = json.loads(said)
        except json.JSONDecodeError:
            return "", log
        name, value = step["tool"], step["input"]
        if name == "answer":
            return value, log
        log.append((step["thought"], name, value, TOOLS[name](value)))
        talk += [{"role": "assistant", "content": said}, {"role": "user", "content": f"Result of {name}: {log[-1][3]}"}]
    return "", log


def right(answer: str, want: list[str]) -> bool:
    return any(re.search(rf"(?<![\d.]){re.escape(w)}(?![\d])", answer.lower()) for w in want)


def exam(most: int = 12) -> tuple[int, float]:
    """How many tasks are solved, and with how many tools on average?"""
    done = [work(t, most) for t, _ in TASKS]
    return sum(right(a, w) for (a, _), (_, w) in zip(done, TASKS, strict=True)), sum(len(log) for _, log in done) / len(done)
