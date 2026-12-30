"""A process with fixed steps and a person who approves: travel expenses in a small office.

It can be stopped at any time, even by a power cut, and goes on where it was. Nothing is ever paid twice.
"""

import json
import re
from collections.abc import Callable
from pathlib import Path

LETTERS = [
    "Train to the customer, 48 euros, receipt attached.", "Hotel for two nights, 310 euros, receipt attached.", "Taxi, 25 euros, I have lost the receipt.",
    "Lunch with a customer, 62 euros, receipt attached.", "A new office chair, 540 euros, receipt attached.",
]


def read(letter: str) -> dict:
    """Stands in for a model that turns a letter into clean data."""
    return {"for": letter.split(",")[0], "euros": int(re.search(r"(\d+) euros", letter)[1]), "receipt": "lost" not in letter}


class Bank:
    """The outside world. What has been paid cannot be taken back."""

    def __init__(self) -> None:
        self.paid: dict[str, int] = {}
        self.orders = 0

    def pay(self, key: str, euros: int) -> None:
        """Each payment has a key. If the same key comes again, nothing happens."""
        self.orders += 1
        self.paid.setdefault(key, euros)


class PowerCut(Exception):
    """The computer goes off in the middle of the work."""


class Process:
    """Fixed steps, in a fixed order. After each one, the state is saved. The rules decide which way to go, and not the model."""

    def __init__(self, file: Path, bank: Bank, small: int = 100) -> None:
        self.file, self.bank, self.small = file, bank, small
        self.cases: dict[str, dict] = json.loads(file.read_text()) if file.exists() else {}

    def save(self) -> None:
        self.file.write_text(json.dumps(self.cases))

    def new(self, name: str, letter: str) -> None:
        self.cases.setdefault(name, {"letter": letter, "at": "read", "log": []})
        self.save()

    def step(self, name: str, cut: Callable[[str], bool] = lambda at: False) -> None:
        """Does exactly one step. `cut` can switch off the power just before the state is saved."""
        c = self.cases[name]
        at = c["at"]
        if at == "read":
            c["data"], c["at"] = read(c["letter"]), "check"
        elif at == "check":
            c["at"] = "ask back" if not c["data"]["receipt"] else "pay" if c["data"]["euros"] <= self.small else "wait for a person"
        elif at == "pay":
            self.bank.pay(name, c["data"]["euros"])
            c["at"] = "done"
        if cut(at):
            raise PowerCut
        c["log"].append(at)
        self.save()

    def go(self, cut: Callable[[str], bool] = lambda at: False) -> None:
        """Works until every case is finished, or has to wait."""
        for name in self.cases:
            while self.cases[name]["at"] in ("read", "check", "pay"):
                self.step(name, cut)

    def decide(self, name: str, yes: bool, who: str) -> None:
        """Only a person can lead a case out of the waiting room."""
        c = self.cases[name]
        if c["at"] != "wait for a person":
            raise ValueError(f"{name} is not waiting for anybody")
        c["at"] = "pay" if yes else "refused"
        c["log"].append(f"{'approved' if yes else 'refused'} by {who}")
        self.save()

    def where(self) -> dict[str, str]:
        return {n: c["at"] for n, c in self.cases.items()}
