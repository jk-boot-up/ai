# Tracing and Cost

**A visitor asks one question, and gets one answer. But what happened in between, how long did it take, and what did it cost? You need a receipt.**

![one in twenty eats up more than half](docs/images/where-does-the-money-go.svg)

Behind one answer, there are often many steps: searching, writing, checking, and writing again. If you only see the bill at the end of the month, you do not know where the money went.

Here, you build a recorder that writes a receipt for each question. With it, you find a few questions that eat up more than half of the money, and put a stop to it.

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
| **trace** | everything that happened for one question |
| **span** | one step in it, with its beginning and end |
| **token** | a piece of a word: this is what models charge for |
| **budget** | a purse for each question |
| **retry** | another attempt, if the last one was not good enough |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for writing down one step | O(1) | O(1) | O(1) |
| Space for a question with s steps | O(s) | O(s) | O(s) |
| Cost of k attempts, if everything so far is read again | one attempt | O(k) | O(k²) |

The model is only a stand-in, and the clock is moved by hand, so nothing is paid here. The prices are an example. Look up what your service charges.

## The code

From [receipt.py](receipt.py):

```python
@dataclass
class Step:
    name: str
    began: float
    ended: float = 0.0
    read: int = 0
    wrote: int = 0
    inside: list[Step] = field(default_factory=list)

    @property
    def took(self) -> float:
        return self.ended - self.began

    @property
    def own(self) -> float:
        """What this step alone costs, in cents."""
        return (self.read * READ + self.wrote * WRITE) / 1000

    @property
    def cost(self) -> float:
        """What it costs with everything that happened inside it."""
        return self.own + sum(s.cost for s in self.inside)

    def all(self) -> list[Step]:
        return [self] + [x for s in self.inside for x in s.all()]
```

```python
@property
def own(self) -> float:
    """What this step alone costs, in cents."""
    return (self.read * READ + self.wrote * WRITE) / 1000
```

```python
@property
def cost(self) -> float:
    """What it costs with everything that happened inside it."""
    return self.own + sum(s.cost for s in self.inside)
```

```python
class Trace:
    """Knows which step is open at the moment, and hangs new ones below it. The clock is moved by hand, so that everybody gets the same times."""

    def __init__(self) -> None:
        self.now, self.open, self.done = 0.0, [], []

    @contextmanager
    def step(self, name: str):
        s = Step(name, self.now)
        (self.open[-1].inside if self.open else self.done).append(s)
        self.open.append(s)
        try:
            yield s
        finally:                       # also if something goes wrong inside
            s.ended = self.now
            self.open.pop()

    def wait(self, seconds: float) -> None:
        self.now += seconds
```

```python
@contextmanager
def step(self, name: str):
    s = Step(name, self.now)
    (self.open[-1].inside if self.open else self.done).append(s)
    self.open.append(s)
    try:
        yield s
    finally:                       # also if something goes wrong inside
        s.ended = self.now
        self.open.pop()
```

```python
def model(t: Trace, name: str, read: int, wrote: int) -> None:
    """Stands in for a paid model: takes time, and costs something for each word."""
    with t.step(name) as s:
        s.read, s.wrote = read, wrote
        t.wait(0.3 + wrote * 0.02)
```

```python
def answer(t: Trace, rng: np.random.Generator, purse: float | None = None) -> Step:
    """One question to a help desk: search, write, check. If the check is not satisfied, it is written again, with everything so far in front of it."""
    with t.step("question") as whole:
        with t.step("search"):
            t.wait(0.2)
        pages, tries = int(rng.integers(2, 6)) * 400, 0
        hard = rng.random() < 0.06
        while True:
            tries += 1
            model(t, f"write, attempt {tries}", 300 + pages + 250 * (tries - 1), int(rng.integers(80, 200)))
            model(t, "check", 500, 5)
            if purse is not None and whole.cost > purse:
                raise TooExpensive
            if rng.random() > (0.93 if hard else 0.1) or tries == 30:
                return whole
```

```python
def lines(s: Step, deep: int = 0) -> list[str]:
    """The receipt, step by step. What happened inside a step stands further to the right."""
    name = "  " * deep + s.name
    return [f"{name:<22} {s.took:>5.1f} s   {s.cost:>5.2f} cents"] + [x for i in s.inside for x in lines(i, deep + 1)]
```

```python
def many(n: int, purse: float | None = None, seed: int = 0) -> tuple[list[Step], int]:
    """A whole day. How many questions had to be broken off, because they became too expensive?"""
    rng, t, stopped = np.random.default_rng(seed), Trace(), 0
    for _ in range(n):
        try:
            answer(t, rng, purse)
        except TooExpensive:
            stopped += 1
    return t.done, stopped
```

| File | What is in it |
| --- | --- |
| [receipt.py](receipt.py) | What did this answer cost? Every step writes down when it began, when it ended, and what it used. |
| [demo.py](demo.py) | Follows one question through a help desk, and writes a receipt for it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_receipt.py](test_receipt.py) | Tests of the receipt. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the average | A few very expensive questions disappear in it |
| Repeating without an end | Every loop needs a largest number of attempts, and a purse |
| Writing down everything that people say | A trace can contain private things. Leave them out, or black them out. |

## When to use it, and when not

- **Yes:** From the first day on which strangers use your program
- **No:** For a program that calls a model only once, the bill is enough

## Try it yourself

1. A step reads 1,000 words and writes 100. Reading costs one thousandth of a cent, and writing five. What does it cost?

   <details><summary>Answer</summary>

   1.5 cents.

   </details>

2. Why does every further attempt cost more than the one before?

   <details><summary>Answer</summary>

   Everything that was tried so far has to be read again.

   </details>

3. The average is 7.6 cents, and half of the questions cost less than 3. How is that possible?

   <details><summary>Answer</summary>

   A few very expensive ones pull the average up.

   </details>

## Sources

- Sigelman and others, *Dapper, a Large-Scale Distributed Systems Tracing Infrastructure*, 2010; the OpenTelemetry documentation about traces.

## The same, written in another way

- 06-tracing-and-cost-v2: with the usual library, not written yet

---

Running AI for real. [All projects](../../index.md)
