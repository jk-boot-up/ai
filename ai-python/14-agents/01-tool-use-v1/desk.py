"""A model that can use a calculator and a calendar. It writes a line, the program reads it, runs the tool, and writes the result underneath."""

import ast
import operator
import re
from datetime import date

from model import ask

DO = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def calculator(task: str) -> str:
    """Works out plus, minus, times and divided by. Everything else is refused, because the text comes from a model."""

    def value(n: ast.AST) -> float:
        if isinstance(n, ast.Constant) and isinstance(n.value, int | float):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in DO:
            return DO[type(n.op)](value(n.left), value(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -value(n.operand)
        raise ValueError("only numbers and + - * / are allowed")

    try:
        return f"{round(value(ast.parse(task.strip(), mode='eval').body), 2):g}" if len(task) < 100 else "too long"
    except (ValueError, SyntaxError, ZeroDivisionError) as e:
        return f"this does not work: {e if isinstance(e, ValueError) else 'write it like 3 * (4 + 5)'}"


def calendar(day: str) -> str:
    """Says which day of the week a date is."""
    try:
        return date.fromisoformat(day.strip()).strftime("%A")
    except ValueError:
        return "this does not work: write the date like 2031-05-17"


TOOLS = {"CALCULATOR": calculator, "CALENDAR": calendar}
RULES = """You can use two tools. To use one, write a single line and nothing else:
CALCULATOR: 12 * (3 + 4)
CALENDAR: 2031-05-17
The calendar says which day of the week a date is. Then you get a line with the RESULT. For every calculation and every date, use a tool.
When you know the result, answer in one short sentence."""
QUESTIONS = [
    ("What is 387 times 46?", "17802"),
    ("A ticket costs 18.75 euros. What do 27 tickets cost?", "506.25"),
    ("What is 9216 divided by 48?", "192"),
    ("I have 5000 euros and spend 1287 and then 964. How much is left?", "2749"),
    ("How many minutes are there in 37 hours?", "2220"),
    ("Which day of the week is 2027-03-09?", "Tuesday"),
    ("Which day of the week is 2026-07-04?", "Saturday"),
    ("Which day of the week was 1969-07-20?", "Sunday"),
    ("Which day of the week is 2028-02-29?", "Tuesday"),
    ("Which day of the week was 1989-11-09?", "Thursday"),
]


def alone(question: str) -> str:
    return ask([{"role": "system", "content": "Answer in one short sentence."}, {"role": "user", "content": question}], 60)["message"][
        "content"
    ].strip()


def find_call(answer: str) -> tuple[str, str] | None:
    """Is there a line with a tool in what the model has written?"""
    m = re.search(rf"^\W*({'|'.join(TOOLS)}):\s*(.+)$", answer, re.M)
    return (m[1], m[2].strip()) if m else None


def with_tools(question: str, most: int = 3) -> tuple[str, list[str]]:
    """Reads what the model writes. If it asks for a tool, runs it, and lets the model go on writing."""
    talk, log = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], []
    for _ in range(most):
        said = ask(talk, 60)["message"]["content"].strip()
        call = find_call(said)
        if not call:
            return said, log
        name, given = call
        log += [f"{name}: {given}", f"RESULT: {TOOLS[name](given)}"]
        talk += [{"role": "assistant", "content": log[-2]}, {"role": "user", "content": log[-1]}]
    return "", log


def right(answer: str, want: str) -> bool:
    return want.lower() in answer.replace(",", "").lower()


def exam(way) -> list[bool]:
    return [right(way(q), want) for q, want in QUESTIONS]
