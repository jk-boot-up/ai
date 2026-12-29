"""Drawing conclusions from facts and rules, forwards and backwards."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    """If all of `needs` are true, then `gives` is true."""

    needs: frozenset[str]
    gives: str


def rule(text: str) -> Rule:
    """Reads "a and b -> c"."""
    left, right = text.split("->")
    return Rule(frozenset(part.strip() for part in left.split(" and ")), right.strip())


def forward(facts: set[str], rules: list[Rule]) -> tuple[set[str], list[Rule]]:
    """Applies rules until nothing new comes out. Returns everything that is known, and the rules in the order in which they were used."""
    known, used = set(facts), []
    news = True
    while news:
        news = False
        for r in rules:
            if r.gives not in known and r.needs <= known:
                known.add(r.gives)
                used.append(r)
                news = True
    return known, used


def backward(goal: str, facts: set[str], rules: list[Rule], asked: tuple[str, ...] = ()) -> list[str] | None:
    """Starts with the question: which rule would prove it, and what would that need? Returns the proof, or None."""
    if goal in facts:
        return [f"{goal}: a fact"]
    if goal in asked:
        return None                        # we are already trying to prove this: do not go round in circles
    for r in rules:
        if r.gives == goal:
            proof = []
            for need in sorted(r.needs):
                part = backward(need, facts, rules, (*asked, goal))
                if part is None:
                    break
                proof += [line for line in part if line not in proof]
            else:
                return [*proof, f"{goal}: because {' and '.join(sorted(r.needs))}"]
    return None


def follows(facts: set[str], rules: list[Rule], goal: str, names: list[str]) -> bool:
    """The slow way that cannot be wrong: look at every possible world. O(2^names)."""
    for number in range(2 ** len(names)):
        world = {name for i, name in enumerate(names) if number >> i & 1}
        if facts <= world and all(r.gives in world or not r.needs <= world for r in rules) and goal not in world:
            return False                   # here is a world in which all facts and rules hold, but not the goal
    return True
