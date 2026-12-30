"""The office for travel expenses, with a library for fixed processes. A real model reads the letters, and the rules decide."""

import json
import operator
import sqlite3
from pathlib import Path
from typing import Annotated, TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from model import text

LETTERS = {
    "case A": "Hi, I took the train to our customer in Lyon, it was 48 euros. The receipt is in the envelope.",
    "case B": "Two nights at the Hotel Astoria came to 310 euros, breakfast included. You will find the receipt attached.",
    "case C": "Sorry, I took a taxi for 25 euros on Tuesday, but I must have lost the receipt somewhere.",
    "case D": "We had lunch with the people from Porto, 62 euros for three of us. Receipt attached!",
    "case E": "My old chair broke, so I bought a new one for 540 euros. The receipt is attached.",
}
FORM = {
    "type": "object",
    "properties": {"what": {"type": "string", "maxLength": 40}, "euros": {"type": "integer"}, "receipt": {"enum": ["attached", "missing"]}},
    "required": ["what", "euros", "receipt"],
}


class Bank:
    """The outside world. Each payment has a key, and with the same key, nothing is paid twice."""

    def __init__(self) -> None:
        self.paid, self.orders, self.cut = {}, 0, False

    def pay(self, key: str, euros: int) -> None:
        self.orders += 1
        self.paid.setdefault(key, euros)
        if self.cut:  # the power goes off just after the payment
            self.cut = False
            raise PowerCut


class PowerCut(Exception):
    """The computer goes off in the middle of the work."""


class Case(TypedDict, total=False):
    """What is known about a case. Each step adds something to it."""

    name: str
    letter: str
    what: str
    euros: int
    receipt: str
    log: Annotated[list[str], operator.add]


def read(c: Case) -> dict:
    """The only step in which a model works: it turns a letter into clean data."""
    a = json.loads(
        text(
            f"Letter from an employee: {c['letter']}",
            "Fill in the form: what was bought, how many euros, and whether the receipt is there.",
            80,
            FORM,
        )
    )
    return a | {"log": ["read"]}


def check(c: Case) -> Command:
    """The rules decide where it goes. A model has no say in this."""
    to = "ask back" if c["receipt"] == "missing" else "pay" if c["euros"] <= 100 else "a person decides"
    return Command(goto=to, update={"log": ["check"]})


def person(c: Case) -> Command:
    """Stops here, for minutes or for weeks, until somebody has decided."""
    answer = interrupt(f"{c['what']}, {c['euros']} euros?")
    return Command(goto="pay" if answer["yes"] else END, update={"log": [f"{'approved' if answer['yes'] else 'refused'} by {answer['who']}"]})


class Office:
    """Builds the process, and keeps every state in a small database."""

    def __init__(self, file: Path | str, bank: Bank) -> None:
        self.bank = bank
        g = StateGraph(Case)
        g.add_node("read", read)
        g.add_node("check", check, destinations=("ask back", "pay", "a person decides"))
        g.add_node("a person decides", person, destinations=("pay", END))
        g.add_node("ask back", lambda c: {"log": ["asked for the receipt"]})
        g.add_node("pay", self.pay)
        g.add_edge(START, "read")
        g.add_edge("read", "check")
        g.add_edge("ask back", END)
        g.add_edge("pay", END)
        self.db = sqlite3.connect(file, check_same_thread=False)
        self.app = g.compile(checkpointer=SqliteSaver(self.db))

    def pay(self, c: Case) -> dict:
        self.bank.pay(c["name"], c["euros"])
        return {"log": ["paid"]}

    def at(self, name: str) -> dict:
        return {"configurable": {"thread_id": name}}

    def start(self, name: str) -> None:
        self.app.invoke({"name": name, "letter": LETTERS[name], "log": []}, self.at(name))

    def go_on(self, name: str) -> None:
        """Goes on from the last state that was saved."""
        self.app.invoke(None, self.at(name))

    def decide(self, name: str, yes: bool, who: str) -> None:
        self.app.invoke(Command(resume={"yes": yes, "who": who}), self.at(name))

    def state(self, name: str) -> tuple[Case, str]:
        s = self.app.get_state(self.at(name))
        return s.values, s.next[0] if s.next else "finished"
