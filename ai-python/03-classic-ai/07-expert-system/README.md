# Expert System

**A car will not start. A program asks a few questions, finds the cause, and says why.**

![his knowledge, written down as rules](docs/images/a-mechanic-in-a-box.svg)

In the 1980s, AI meant expert systems: programs that know what an expert knows. Somebody sat down with a mechanic or a doctor, and wrote their knowledge down as rules.

Such a program asks questions, finds the cause, says how sure it is, and gives its reasons. The last point is something that today's huge models find hard. Its weakness is just as clear: it knows only what somebody has written down.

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
| **knowledge base** | all the rules, kept apart from the program that uses them |
| **inference engine** | the program that applies the rules, whatever they are about |
| **certainty factor** | how sure a rule is, from 0 to 1 |
| **explanation** | the list of rules that led to the answer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, r rules with s signs | O(r · s) | O(r · s) | O(r · s) |
| Questions asked | only the ones that matter | a few | one for each sign, and never the same one twice |
| Space | O(signs) | O(signs) | O(signs + rules) |
| Quality | the case is in the rules: as good as the expert | a rare case: a weak hint | nobody wrote it down: I do not know |

`together` treats the reasons as if they were independent. They rarely are: a click and dark lamps have the same cause. So take the 96% as "very sure", and not as a measured probability.

## The code

From [mechanic.py](mechanic.py):

```python
@dataclass(frozen=True)
class Rule:
    """If all these signs are there, then this is the cause, and we are so sure of it (0 to 1)."""

    signs: tuple[str, ...]
    cause: str
    sure: float
```

```python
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
```

```python
def together(a: float, b: float) -> float:
    """Two reasons for the same cause make it surer, but never more than certain: each one takes its share of the doubt that is left."""
    return a + b * (1 - a)
```

| File | What is in it |
| --- | --- |
| [mechanic.py](mechanic.py) | A mechanic's knowledge as rules, with questions, how sure it is, and a reason for every answer. |
| [demo.py](demo.py) | Follows a driver whose car does not start, and a program that knows what a mechanic knows. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_mechanic.py](test_mechanic.py) | Tests of the questions, the conclusions and how sure they are. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Knowledge mixed into the program | Keep the rules in a list. Then the mechanic can change them without a programmer. |
| Adding up how sure two rules are | 80% and 50% are not 130%. Each reason takes a share of the doubt that is left. |
| Hiding that nothing was found | "I do not know" is a good answer. A wild guess is not. |

## When to use it, and when not

- **Yes:** A small field with clear rules, where reasons matter: machines, taxes, safety
- **No:** Pictures, speech, or knowledge that nobody can put into words

## Try it yourself

1. Add a rule for a flat tyre. Why does it not belong here?

   <details><summary>Answer</summary>

   The tyre has nothing to do with starting. A small system stays good because it keeps to its field.

   </details>

2. Three rules of 50% speak for the same cause. How sure is that?

   <details><summary>Answer</summary>

   87.5%: the doubt is halved three times, to one eighth.

   </details>

3. The program asks about the lamps first. Who decides that?

   <details><summary>Answer</summary>

   The order of the rules. A good system would ask first for the sign that tells it the most.

   </details>

## Sources

- Shortliffe and Buchanan, *A Model of Inexact Reasoning in Medicine*, 1975.
- The rules are made up for this project; do not repair a real car with them.

---

Classic AI. [All projects](../../index.md)
