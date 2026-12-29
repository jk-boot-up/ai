# Knowledge Graph

**Who is related to whom at a big family party? Small sentences become a net, and the net answers questions.**

![each arrow says: is a parent of](docs/images/a-big-family-party.svg)

Knowledge can be cut into tiny sentences with three parts: Paul, parent of, Lena. Put many of them together, and you get a net, a knowledge graph. It answers questions, joins facts that nobody has joined before, and shows how two things are connected.

Search engines use such nets to answer "how tall is this mountain", and language models use them to look facts up in place of guessing.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **triple** | a fact with three parts: subject, relation, object |
| **entity** | a thing or a person in the net |
| **relation** | how two things are connected; the arrow between them |
| **query** | a question with blanks, such as: who is a parent of Nina? |
| **inference** | adding facts that follow from others |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to find facts, n in the store | O(1): nothing fits | O(answers) | O(n): a question without any given word |
| Time for a question with several parts | the first part gives few answers | O(answers of all parts) | every part fits almost everything |
| Space | O(n) | O(n) | O(n), times three for the index |
| Connection between two things | O(1) | O(n) | O(n) |

## The code

From [family.py](family.py):

```python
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
```

```python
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
```

| File | What is in it |
| --- | --- |
| [family.py](family.py) | Knowledge as small sentences with three words, questions with blanks, and new facts from old ones. |
| [demo.py](demo.py) | Follows somebody at a family party who tries to understand who is related to whom. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_family.py](test_family.py) | Tests of the store, the questions and the facts that follow. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Two people with the same name | Give each one a number of its own, and keep the name as a fact |
| Taking a missing fact for a no | Nobody wrote down Lena's mother. She has one all the same. |
| Forgetting to update what was concluded | If a fact is taken away, everything that followed from it has to go too |

## When to use it, and when not

- **Yes:** Facts about things and how they are connected
- **Yes:** Questions that lead over several steps
- **No:** Plain tables with the same columns for everybody: use a database

## Try it yourself

1. How do you ask for all uncles and aunts?

   <details><summary>Answer</summary>

   `?u sibling-of ?p` together with `?p parent-of ?c`.

   </details>

2. Who is connected with whom through a place of work?

   <details><summary>Answer</summary>

   `?a works-as ?w` and `?b works-as ?w`. Here nobody is, because a baker and a teacher share nothing.

   </details>

3. Why does the program look for the shortest connection?

   <details><summary>Answer</summary>

   With enough steps, everything is connected with everything. Only short chains say something.

   </details>

## Sources

- Quillian, *Semantic Memory*, 1968.
- The family is made up.

---

Classic AI. [All projects](../../index.md)
