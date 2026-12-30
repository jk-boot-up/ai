"""Repairing small programs until their tests pass: a real model reads the complaints of the tests, and writes the program again."""

import subprocess
import sys
import tempfile
from pathlib import Path

from model import ask

PROGRAMS = {
    "largest": (
        "def largest(numbers):\n    best = 0\n    for n in numbers:\n        if n > best:\n            best = n\n    return best\n",
        ["largest([3, 9, 4]) == 9", "largest([-3, -1]) == -1"],
    ),
    "initials": ("def initials(name):\n    return name[0]\n", ["initials('Ada Byron') == 'AB'", "initials('Tom') == 'T'"]),
    "is_leap": (
        "def is_leap(year):\n    return year % 4 == 0\n",
        ["is_leap(2024) is True", "is_leap(1900) is False", "is_leap(2000) is True", "is_leap(2023) is False"],
    ),
    "clock": (
        "def clock(minutes):\n    return f'{minutes / 60}:{minutes % 60}'\n",
        ["clock(125) == '2:05'", "clock(60) == '1:00'", "clock(9) == '0:09'"],
    ),
    "unique": ("def unique(items):\n    return list(set(items))\n", ["unique([3, 1, 3, 2, 1]) == [3, 1, 2]", "unique([]) == []"]),
    "price": (
        "def price(pieces):\n    # 10 euros each; from 5 pieces on, 20 percent off\n    return pieces * 10\n",
        ["price(1) == 10", "price(4) == 40", "price(5) == 40", "price(10) == 80"],
    ),
}


def test(code: str, tests: list[str]) -> list[str]:
    """Runs the tests in a program of their own, in an empty folder, and with a time limit. So a mistake cannot do much harm."""
    lines = [code, "import sys"]
    for t in tests:
        call = t.rsplit(" == ", 1)[0].rsplit(" is ", 1)[0]
        lines += [
            "try:",
            f"    if not ({t}):",
            f"        print({t!r}, 'failed, it gave', repr({call}))",
            "except Exception as e:",
            f"    print({t!r}, 'broke:', type(e).__name__, e)",
        ]
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "program.py"
        file.write_text("\n".join(lines))
        try:
            r = subprocess.run([sys.executable, "-I", str(file)], capture_output=True, text=True, timeout=5, cwd=folder)
        except subprocess.TimeoutExpired:
            return ["it never ends"]
    return r.stdout.splitlines() or ([r.stderr.strip().splitlines()[-1]] if r.returncode else [])


def cut_out(answer: str) -> str:
    """The program out of the answer, without the talking around it."""
    return (answer.split("```")[1].removeprefix("python").strip("\n") if "```" in answer else answer.strip()) + "\n"


def repair(name: str, most: int = 4, show: bool = True) -> tuple[bool, list[tuple[str, list[str]]]]:
    """Write, test, read the complaints, write again. With show=False, the model only hears that something is wrong."""
    code, tests = PROGRAMS[name]
    failed, log = test(code, tests), []
    talk = [{"role": "system", "content": "You repair small Python functions. Answer only with the whole corrected function in a code block."}]
    for _ in range(most):
        complaint = "The tests say:\n" + "\n".join(failed) if show else "Something is wrong with it."
        talk.append({"role": "user", "content": f"```python\n{code}```\n{complaint}\nRepair the function."})
        said = ask(talk, 400)["message"]["content"]
        talk.append({"role": "assistant", "content": said})
        code = cut_out(said)
        failed = test(code, tests)
        log.append((code, failed))
        if not failed:
            return True, log
    return False, log


def healed(most: int, show: bool = True) -> int:
    return sum(repair(n, most, show)[0] for n in PROGRAMS)
