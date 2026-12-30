"""Nora hears, thinks, uses tools and speaks, and nothing of it ever leaves this computer."""

import json
import urllib.error
import wave
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch
from model import text
from voice import RATE, Ear, correct, learn, picture, recordings, say, speaker, write_down

NUMBERS = {"one": 1, "nine": 9, "ten": 10}
TOOLS = {
    "timer": "starts a timer; about: how many minutes",
    "note": "writes something on the shopping list; about: what",
    "list": "reads the shopping list aloud",
    "lamp": "switches the lamp; about: on or off",
    "clock": "tells the time",
    "answer": "all other questions; about: nothing",
}
EXAMPLES = """
Examples:
name a river -> answer, about: nothing
we are out of oil -> note, about: oil
it is too dark in here -> lamp, about: on
the eggs need nine minutes -> timer, about: 9
what did i want to buy -> list, about: nothing"""


@dataclass
class Kitchen:
    """What the tools can change. There are no other tools, and so nothing else can happen."""

    now: int = 21 * 60 + 40  # a clock that stands still, so that everybody hears the same thing
    timer: int | None = None
    notes: list[str] = field(default_factory=list)
    lamp: bool = False

    def use(self, tool: str, about: str) -> str:
        """Does it, and says what has really happened."""
        if tool == "timer":
            n = NUMBERS.get(about, int(about) if about.isdigit() else 0)
            if not 1 <= n <= 60:
                return "for how many minutes?"
            self.timer = self.now + n
            return f"timer for {n} minutes"
        if tool == "note" and about:
            self.notes += [about] if about not in self.notes else []
            return f"{about} is on the list"
        if tool == "list":
            return "on the list: " + ", ".join(self.notes) if self.notes else "the list is empty"
        if tool == "lamp" and about in ("on", "off"):
            self.lamp = about == "on"
            return f"the lamp is {about}"
        if tool == "clock":
            return f"it is {self.now // 60 - 12} {self.now % 60}"
        return about if tool == "answer" and about else "please say that again"


def by_rule(words: list[str]) -> tuple[str, str] | None:
    """The quick way. Most sentences in a kitchen are always the same, and nobody has to think about them."""
    words = [w for w in words if w not in ("please", "a", "for", "me", "some")]
    match words:
        case ["timer", n] | ["timer", n, "minutes"] if n in NUMBERS:
            return "timer", n
        case ["note", what] if what not in ("notes", "note", "list"):
            return "note", what
        case ["list", "all", "notes"] | ["list", "notes"]:
            return "list", ""
        case ["lamp", ("on" | "off") as how]:
            return "lamp", how
        case ["is", "it", "late"]:
            return "clock", ""
    return None


def by_thinking(sentence: str) -> tuple[str, str]:
    """The slow way: the language model chooses a tool, and fills in the form."""
    form = {
        "type": "object",
        "properties": {"tool": {"enum": list(TOOLS)}, "about": {"type": "string", "maxLength": 40}},
        "required": ["tool", "about"],
    }
    rules = (
        "You are Nora, a helper in a kitchen. Choose a tool for what you have heard.\n" + "\n".join(f"{k}: {v}" for k, v in TOOLS.items()) + EXAMPLES
    )
    try:
        a = json.loads(text(sentence, rules, 60, form))
        if a["tool"] == "answer":  # a second look, now without all the tools in its head
            a["about"] = text(sentence, "Answer with one single word.", 12)
    except json.JSONDecodeError, urllib.error.URLError, TimeoutError:
        return "answer", "please say that again"
    return a["tool"], a["about"].strip().lower().rstrip(".")


class Nora:
    """Everything one after the other: ear, dictionary, name, rule or thinking, tool, mouth."""

    def __init__(self, ear: Ear) -> None:
        self.ear, self.kitchen, self.thought = ear, Kitchen(), 0

    def hear(self, sound: np.ndarray, noise: float = 0.05) -> str:
        return correct(write_down(self.ear, [picture(sound, noise)])[0][0])

    def obey(self, heard: str) -> str:
        """Only listens if somebody says her name first. Everything else is none of her business, and is forgotten at once."""
        words = heard.split()
        if not words or words[0] != "nora":
            return ""
        plan = by_rule(words[1:])
        if plan is None:
            self.thought += 1
            plan = by_thinking(" ".join(words[1:]))
        return self.kitchen.use(*plan)


def train(steps: int = 400) -> Ear:
    """Practises in a quiet room and next to a running tap. Otherwise, it would understand nothing as soon as something sizzles in the pan."""
    torch.set_num_threads(2)
    quiet, loud = recordings(500, 0, 0.05), recordings(500, 9000, 0.15)
    ear = Ear()
    learn(ear, quiet[0] + loud[0], quiet[1] + loud[1], steps=steps)
    return ear


def spoken(sentence: str, seed: int) -> np.ndarray:
    """A stranger says a sentence. Each seed is another voice."""
    r = np.random.default_rng(seed)
    return say(sentence, speaker(r), r)


def aloud(reply: str) -> np.ndarray:
    """Nora's own voice. She only has sounds for some letters, so the others are replaced by similar ones."""
    names = {"1": "one", "9": "nine", "10": "ten", "40": "forty"}
    t = " ".join(names.get(w.strip(",:?"), w.strip(",:?")) for w in reply.lower().split())
    t = t.translate(
        str.maketrans({"h": None, "b": "p", "d": "t", "g": "k", "c": "k", "v": "f", "w": "u", "y": "i", "z": "s", "q": "k", "x": "s", "j": "i"})
    )
    r = np.random.default_rng(3)
    return say("".join(c for c in t if c.isalpha() or c == " "), {"pitch": 200.0, "mouth": 1.1, "speed": 0.95}, r)


def save(sound: np.ndarray, file: Path) -> None:
    with wave.open(str(file), "wb") as w:
        w.setparams((1, 2, RATE, len(sound), "NONE", ""))
        w.writeframes((sound / np.abs(sound).max() * 28_000).astype("<i2").tobytes())
