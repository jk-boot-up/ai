# A Change That May Not Make Things Worse

**Somebody shortens the instructions for a model. It looks harmless. Who notices that something is broken now?**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![better on average, and still not good enough](docs/images/a-careful-change.svg)

A program does what it says. A model does what it makes of your instructions, and a single different sentence can change everything. So there has to be a gate through which every new version must pass.

A real model sorts the letters of a shop. Twelve letters with the right answers are its exam, and four of them must never go wrong. You watch three changes at the gate. Two of them are sent back, and one of these was even better on average.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **regression** | something that used to work, and no longer does |
| **golden set** | examples whose right answer is known |
| **gate** | a check that every new version has to pass before it is used |
| **critical case** | an example that must never go wrong, however good the average is |
| **held-out examples** | examples that nobody looked at while improving |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Questions for one exam with n letters | O(n) | O(n) | O(n) |
| Time to compare two versions | O(n) | O(n) | O(n) |
| Letters needed to be sure of a small difference | a dozen | a hundred | several thousand |

## The code

From [gate.py](gate.py):

```python
def read(letter: str, version: str) -> tuple[tuple[str, str], int]:
    a = ask([{"role": "system", "content": VERSIONS[version]}, {"role": "user", "content": letter}], 40, FORM)
    try:
        j = json.loads(a["message"]["content"])
    except json.JSONDecodeError:
        return ("", ""), a["read"]
    return (j["order"].strip() or "none", j["wish"]), a["read"]
```

```python
def exam(version: str, cases: list = CASES) -> Report:
    got = [read(t, version) for t, _, _ in cases]
    return Report([g == want for (g, _), (_, want, _) in zip(got, cases, strict=True)], sum(n for _, n in got))
```

```python
def gate(old: Report, new: Report, cases: list = CASES) -> tuple[bool, list[str]]:
    """Lets a new version in only if it is not worse in all, and does not get any of the untouchable cases wrong. Says why."""
    why = [f"must never go wrong: {t}" for (t, _, must), ok in zip(cases, new.right, strict=True) if must and not ok]
    if new.score < old.score:
        why.append(f"only {new.score} right, and it was {old.score} before")
    return not why, why
```

```python
def moved(old: Report, new: Report, cases: list = CASES) -> tuple[list[str], list[str]]:
    """What has got better, and what has got worse? The sum alone does not show that."""
    both = list(zip(cases, old.right, new.right, strict=True))
    return [c[0] for c, a, b in both if b and not a], [c[0] for c, a, b in both if a and not b]
```

```python
@dataclass
class Report:
    right: list[bool]
    read: int

    @property
    def score(self) -> int:
        return sum(self.right)
```

| File | What is in it |
| --- | --- |
| [gate.py](gate.py) | A change that may not make things worse: a gate with examples, which every new version has to pass. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows a change in the prompt that looked quite harmless. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_gate.py](test_gate.py) | Tests of the gate. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the average | Eight are better than seven, but one that must never go wrong was broken |
| Improving and testing with the same letters | After a while, you only learn the exam by heart. Keep some that nobody has looked at. |
| Trying it once, and being satisfied | What works with one letter can break three others |

## When to use it, and when not

- **Yes:** Before every change of the instructions, of the model, or of its settings
- **No:** As a substitute for people who read real letters now and then. The gate only knows what is in the exam.

## Try it yourself

1. The careful version gets 8 of 12, and the old one 7. Why is it not let in?

   <details><summary>Answer</summary>

   It gets one of the four letters wrong that must never go wrong.

   </details>

2. Which mistake is worse: cancelling an order by accident, or not recognising a complaint?

   <details><summary>Answer</summary>

   The first one. So the letter with do not cancel is one of the four.

   </details>

3. What do you do with a mistake that a customer reports?

   <details><summary>Answer</summary>

   Put it into the exam, together with the right answer. Then it can never come back unnoticed.

   </details>

## Sources

- Ribeiro and others, *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList*, 2020.

---

Running AI for real. [All projects](../../index.md)
