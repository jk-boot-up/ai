"""Knowledge as small sentences with three words, questions with blanks, and new facts from old ones."""

from collections import deque

Fact = tuple[str, str, str]


class Knowledge:
    """Stores facts such as (Ann, parent of, Ben), and finds them by any of their three parts. Finding costs O(answers)."""

    def __init__(self) -> None:
        self.facts: set[Fact] = set()
        self._index: dict[tuple[int, str], set[Fact]] = {}

    def add(self, *fact: str) -> bool:
        """Adds one fact, and says whether it was new."""
        if fact in self.facts:
            return False
        self.facts.add(fact)
        for place, word in enumerate(fact):
            self._index.setdefault((place, word), set()).add(fact)
        return True

    def find(self, subject: str | None = None, relation: str | None = None, thing: str | None = None) -> list[Fact]:
        """All facts that fit; None stands for "anything"."""
        given = [self._index.get((place, word), set()) for place, word in enumerate((subject, relation, thing)) if word is not None]
        return sorted(set.intersection(*given) if given else self.facts)

    def ask(self, *patterns: str) -> list[dict[str, str]]:
        """Answers questions such as "?x parent of Ben", "?x lives in Rome": all patterns have to be true together."""
        answers = [{}]
        for pattern in patterns:
            first, *middle, last = pattern.split()
            relation = " ".join(middle)
            following = []
            for answer in answers:
                a, b = answer.get(first, first), answer.get(last, last)
                for s, _, t in self.find(None if a.startswith("?") else a, relation, None if b.startswith("?") else b):
                    if a == b and s != t:
                        continue
                    following.append({**answer, **({a: s} if a.startswith("?") else {}), **({b: t} if b.startswith("?") else {})})
            answers = following
        return answers

    def connection(self, start: str, goal: str) -> list[Fact]:
        """The shortest chain of facts that joins two things, by wide search."""
        waiting, came_from = deque([start]), {start: None}
        while waiting:
            now = waiting.popleft()
            if now == goal:
                chain = []
                while came_from[now]:
                    now, fact = came_from[now]
                    chain.append(fact)
                return chain[::-1]
            for fact in self.find(subject=now) + self.find(thing=now):
                other = fact[2] if fact[0] == now else fact[0]
                if other not in came_from:
                    came_from[other] = (now, fact)
                    waiting.append(other)
        return []


def grow(known: Knowledge) -> int:
    """Adds what follows: grandparents, siblings and cousins. Returns how many facts are new."""
    before = len(known.facts)
    for a in known.ask("?a parent-of ?b", "?b parent-of ?c"):
        known.add(a["?a"], "grandparent-of", a["?c"])
    for a in known.ask("?p parent-of ?x", "?p parent-of ?y"):
        if a["?x"] != a["?y"]:
            known.add(a["?x"], "sibling-of", a["?y"])
    for a in known.ask("?p sibling-of ?q", "?p parent-of ?x", "?q parent-of ?y"):
        known.add(a["?x"], "cousin-of", a["?y"])
    return len(known.facts) - before
