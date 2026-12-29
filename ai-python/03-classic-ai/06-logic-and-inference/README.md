# Logic and Inference

**Who ate the cake? A detective draws conclusions from facts and rules, forwards and backwards.**

![from the facts at the bottom to the answer at the top](docs/images/one-thing-leads-to-another.svg)

For a long time, people believed that AI would be built from logic: write down what is true, write down how one thing follows from another, and let the computer draw the conclusions.

It works, and it has one great strength: every answer comes with a proof. This project does it in both directions. Forwards, from the facts to everything that follows. And backwards, from a question to the facts that prove it.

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
| **fact** | something that is known to be true |
| **rule, or implication** | if these things are true, then that one is true as well |
| **forward chaining** | from the facts to all that follows |
| **backward chaining** | from the question back to the facts |
| **sound** | nothing false ever comes out, as long as the facts and rules are true |
| **closed world** | what cannot be proved counts as false. Handy, but dangerous. |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Forwards, r rules | O(r): the rules stand in a good order | O(r²) | O(r²) |
| Backwards | O(1): the question is a fact | only the rules that matter for the question | exponential, if the same thing is proved again and again |
| Trying every world, n things | O(2ⁿ) | O(2ⁿ) | O(2ⁿ) |
| Space | O(facts) | O(facts) | O(facts + rules) |

## The code

From [detective.py](detective.py):

```python
@dataclass(frozen=True)
class Rule:
    """If all of `needs` are true, then `gives` is true."""

    needs: frozenset[str]
    gives: str
```

```python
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
```

```python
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
```

```python
def follows(facts: set[str], rules: list[Rule], goal: str, names: list[str]) -> bool:
    """The slow way that cannot be wrong: look at every possible world. O(2^names)."""
    for number in range(2 ** len(names)):
        world = {name for i, name in enumerate(names) if number >> i & 1}
        if facts <= world and all(r.gives in world or not r.needs <= world for r in rules) and goal not in world:
            return False                   # here is a world in which all facts and rules hold, but not the goal
    return True
```

| File | What is in it |
| --- | --- |
| [detective.py](detective.py) | Drawing conclusions from facts and rules, forwards and backwards. |
| [demo.py](demo.py) | Follows a detective who finds out who ate the cake. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_detective.py](test_detective.py) | Tests: both directions agree with looking at every possible world. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Turning a rule round | Rain makes the street wet, but a wet street does not prove rain |
| Taking "cannot be proved" for "false" | Perhaps a fact is only missing |
| Rules in a circle | Remember what you are already trying to prove, or the program never ends |

## When to use it, and when not

- **Yes:** Rules that are really certain: laws, prices, safety checks
- **Yes:** When every answer needs a reason
- **No:** Things that are only probable, such as pictures or language

## Try it yourself

1. Add the fact that Mia has chocolate on her sleeve. Who ate the cake now?

   <details><summary>Answer</summary>

   Still only Tom can be proved. There is no rule yet that says that Mia ate it.

   </details>

2. Which facts can be taken away without losing the proof?

   <details><summary>Answer</summary>

   None of the four. Each one is needed.

   </details>

3. When is backwards better than forwards?

   <details><summary>Answer</summary>

   With thousands of facts and one question: it only touches what matters for that question.

   </details>

## Sources

- The rule that is used here is over two thousand years old; its Latin name is modus ponens.
- The case of the cake is made up.

---

Classic AI. [All projects](../../index.md)
