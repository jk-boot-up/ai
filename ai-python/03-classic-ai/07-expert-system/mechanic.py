"""A mechanic's knowledge as rules, with questions, how sure it is, and a reason for every answer."""

from collections.abc import Callable
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Rule:
    """If all these signs are there, then this is the cause, and we are so sure of it (0 to 1)."""

    signs: tuple[str, ...]
    cause: str
    sure: float


QUESTIONS = {
    "the lamps are dark": "Are the lamps dark?",
    "it only clicks": "Do you hear only a click when you turn the key?",
    "the engine turns": "Does the engine turn, but not start?",
    "the tank is empty": "Does the fuel gauge show empty?",
    "it smells of fuel": "Does it smell of fuel?",
    "it is very cold": "Is it very cold outside?",
}

RULES = [
    Rule(("the lamps are dark",), "the battery is flat", 0.8),
    Rule(("it only clicks",), "the battery is flat", 0.5),
    Rule(("it is very cold", "it only clicks"), "the battery is flat", 0.6),
    Rule(("the engine turns", "the tank is empty"), "there is no fuel", 0.95),
    Rule(("the engine turns", "it smells of fuel"), "the spark plugs are wet", 0.7),
    Rule(("the lamps are bright", "it only clicks"), "the starter is broken", 0.75),
]

ADVICE = {"the battery is flat": "charge it, or start with the help of another car", "there is no fuel": "fill the tank",
          "the spark plugs are wet": "wait ten minutes, and try again", "the starter is broken": "call a garage"}


@dataclass
class Mechanic:
    """Asks only what is needed, and remembers every answer. `ask` gets a question, and returns yes or no."""

    ask: Callable[[str], bool]
    rules: list[Rule] = field(default_factory=lambda: list(RULES))
    answers: dict[str, bool] = field(default_factory=dict)

    def is_there(self, sign: str) -> bool:
        if sign == "the lamps are bright":
            return not self.is_there("the lamps are dark")
        if sign not in self.answers:
            self.answers[sign] = self.ask(QUESTIONS[sign])
        return self.answers[sign]

    def diagnose(self) -> list[tuple[str, float, list[Rule]]]:
        """All causes with how sure we are, and the rules that speak for them; the surest first."""
        found: dict[str, tuple[float, list[Rule]]] = {}
        for r in self.rules:
            if all(self.is_there(sign) for sign in r.signs):
                sure, why = found.get(r.cause, (0.0, []))
                found[r.cause] = (together(sure, r.sure), [*why, r])
        return sorted(((cause, sure, why) for cause, (sure, why) in found.items()), key=lambda item: -item[1])


def together(a: float, b: float) -> float:
    """Two reasons for the same cause make it surer, but never more than certain: each one takes its share of the doubt that is left."""
    return a + b * (1 - a)
