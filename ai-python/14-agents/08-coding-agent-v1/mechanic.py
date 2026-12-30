"""Repairing a small program until its tests pass, by hand: try one small change after the other, and let the tests decide."""

import ast
import copy
from collections.abc import Iterator

PROGRAMS = {
    "largest": (
        "def largest(numbers):\n    best = numbers[0]\n    for n in numbers:\n        if n < best:\n            best = n\n    return best\n",
        [("largest([3, 9, 4])", 9), ("largest([5])", 5), ("largest([-3, -1])", -1)],
    ),
    "average": (
        "def average(numbers):\n    total = 1\n    for n in numbers:\n        total += n\n    return total / len(numbers)\n",
        [("average([2, 4])", 3), ("average([10])", 10), ("average([1, 2, 3])", 2)],
    ),
    "shipping": (
        "def shipping(euros):\n    if euros > 50:\n        return 0\n    return 5\n",
        [("shipping(49)", 5), ("shipping(50)", 0), ("shipping(80)", 0)],
    ),
    "countdown": (
        "def countdown(n):\n    steps = []\n    while n > 1:\n        steps.append(n)\n        n -= 1\n    return steps\n",
        [("countdown(3)", [3, 2, 1, 0]), ("countdown(0)", [0])],
    ),
    "initials": (
        "def initials(name):\n    return name[0]\n",
        [("initials('Ada Byron')", "AB"), ("initials('Tom')", "T")],
    ),
}
COMPARE = [ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq]
SUMS = [ast.Add, ast.Sub, ast.Mult, ast.Div]


class TooLong(Exception):
    """The program has run in a circle."""


def run(code: str, call: str, most: int = 2000) -> object:
    """Runs a program with a counter in each loop, so that it cannot go on for ever."""
    tree = ast.parse(code)
    for n in ast.walk(tree):
        if isinstance(n, ast.While | ast.For):
            n.body.insert(0, ast.parse("_tick()").body[0])
    left = [most]

    def tick() -> None:
        left[0] -= 1
        if left[0] < 0:
            raise TooLong("it never ends")

    space = {"_tick": tick}
    exec(compile(ast.fix_missing_locations(tree), "program", "exec"), space)  # only for the small programs in this file, never for strange ones
    return eval(call, space)


def test(code: str, tests: list[tuple[str, object]]) -> list[str]:
    """Runs all the tests, and says for each failure what came out and what should have."""
    failed = []
    for call, want in tests:
        try:
            got = run(code, call)
            if got != want:
                failed.append(f"{call} gives {got}, but should give {want}")
        except Exception as e:
            failed.append(f"{call} breaks: {e}")
    return failed


def changes(code: str) -> Iterator[tuple[str, str]]:
    """Every program that differs from this one in a single small thing."""
    tree = ast.parse(code)
    nodes = list(ast.walk(tree))
    for i, n in enumerate(nodes):
        options = []
        if isinstance(n, ast.Compare):
            options = [("ops", [c()], f"line {n.lineno}: {ast.unparse(n)} becomes ") for c in COMPARE if c is not type(n.ops[0])]
        elif isinstance(n, ast.AugAssign | ast.BinOp):
            options = [("op", c(), f"line {n.lineno}: {ast.unparse(n)} becomes ") for c in SUMS if c is not type(n.op)]
        elif isinstance(n, ast.Constant) and isinstance(n.value, int):
            options = [("value", n.value + d, f"line {n.lineno}: {n.value} becomes ") for d in (-1, 1)]
        for field, value, text in options:
            other = copy.deepcopy(tree)
            m = list(ast.walk(other))[i]
            setattr(m, field, value)
            yield ast.unparse(other) + "\n", text + ast.unparse(m)


def repair(code: str, tests: list[tuple[str, object]], depth: int = 2) -> tuple[str | None, list[str], int]:
    """First tries every single change, then two at once. The tests alone decide. Returns the program, what was changed, and how many were tried."""
    level, tried, seen = [(code, [])], 0, {code}
    for _ in range(depth):
        following = []
        for old, log in level:
            for new, what in changes(old):
                if new in seen:
                    continue
                seen.add(new)
                tried += 1
                if not test(new, tests):
                    return new, [*log, what], tried
                following.append((new, [*log, what]))
        level = following
    return None, [], tried
