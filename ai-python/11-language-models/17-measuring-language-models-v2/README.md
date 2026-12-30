# Measuring Language Models with PyTorch

**Three real small models take the same exam. One of them chooses well and writes badly. How can that be?**

> **Needs a bigger machine.** Real exams have tens of thousands of questions. For a large model, that takes several hours on a graphics chip.

![tasting is easier than cooking](docs/images/choosing-is-easier-than-writing.svg)

How do you examine a language model that can only go on with texts? You show it two sentences, and see which one surprises it less.

Three story writers of different sizes take this exam. You see what exactly each of them can do, why choosing is easier than writing, and how to calculate whether a difference is only luck.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 31 seconds and about 410 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **minimal pair** | two sentences that differ in one word, and only one is right |
| **log-likelihood scoring** | whatever surprises the model less is its answer |
| **skill breakdown** | one mark for each ability, and not just one for everything |
| **generative evaluation** | letting it write freely, and marking that |
| **McNemar's test** | is the difference between two models only luck? |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for q questions with n words | O(q · n · w) | O(q · n · w) | O(q · n · w) |
| Time for free writing | O(q · n · w), with a notebook | O(q · n² · w) | O(q · n² · w) |
| What the mark says | a lot, if it is split up | something | nothing, if guessing is just as good |

## The code

From [exam.py](exam.py):

```python
def exam(n: int, seed: int = 1) -> list[tuple[str, str, str]]:
    """Two sentences each time, of which only one is right. The third value says what is being tested."""
    r, out = random.Random(seed), []
    for _ in range(n):
        kind = r.choice(["animals", "she or he", "things", "memory"])
        p, a, place = r.choice(list(PEOPLE)), r.choice(list(ANIMALS)), r.choice(PLACES)
        other = r.choice([x for x in ANIMALS if x != a])
        if kind == "animals":
            start = f"one day {p} went to the {place} . in the {place} {PEOPLE[p]} met a {a} . the {a}"
            good, bad = ANIMALS[a], ANIMALS[other]
        elif kind == "she or he":
            start = f"one day {p} went to the {place} . in the {place}"
            good, bad = PEOPLE[p], "he" if PEOPLE[p] == "she" else "she"
        elif kind == "things":
            t = r.choice(list(THINGS))
            wrong = r.choice([x for x in THINGS if THINGS[x] != THINGS[t]])
            start = f"one day {p} went to the {place} . in the {place} {PEOPLE[p]} met a {a} . the {a} {ANIMALS[a]} loudly . {PEOPLE[p]} {THINGS[t]} a"
            good, bad = t, wrong
        else:
            start = f"a {a} lived in the {place} . it {ANIMALS[a]} every night . {p} could not sleep . {PEOPLE[p]} brought the {a} a book . from then on the"
            good, bad = a, other
        out.append((f"{start} {good}", f"{start} {bad}", kind))
    return out
```

```python
@torch.no_grad()
def surprises(net: Writer, texts: list[str]) -> torch.Tensor:
    """The total surprise at each text."""
    rows = [[NUMBER[w] for w in t.split()] for t in texts]
    long = max(map(len, rows))
    x = torch.tensor([r + [0] * (long - len(r)) for r in rows])
    y = torch.tensor([r[1:] + [-100] * (long - len(r)) for r in rows])
    return nn.functional.cross_entropy(net(x[:, :-1]).transpose(1, 2), y, ignore_index=-100, reduction="none").sum(1)
```

```python
def take(net: Writer, questions: list[tuple[str, str, str]]) -> torch.Tensor:
    """Which of the two sentences surprises it less? Right, if it is the right one."""
    return surprises(net, [q[0] for q in questions]) < surprises(net, [q[1] for q in questions])
```

```python
def by_kind(right: torch.Tensor, questions: list[tuple[str, str, str]]) -> dict[str, float]:
    out = {}
    for kind in sorted({q[2] for q in questions}):
        who = torch.tensor([q[2] == kind for q in questions])
        out[kind] = right[who].float().mean().item()
    return out
```

```python
@torch.no_grad()
def free_writing(net: Writer, many: int = 150, seed: int = 0) -> float:
    """Lets it write stories, and has them marked by the strict teacher."""
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[tale(r).split()[0]]] for _ in range(many)])
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(net(x)[:, -1].softmax(1), 1, generator=g)], 1)
    return sum(not mistakes(" ".join(WORDS[i] for i in row).split(" <end>")[0]) for row in x.tolist()) / many
```

```python
def chance_of_luck(a: torch.Tensor, b: torch.Tensor) -> float:
    """McNemar's test: only questions count in which exactly one of them is right. How likely would such a difference be by pure luck?"""
    only_a, only_b = int((a & ~b).sum()), int((b & ~a).sum())
    return float(stats.binomtest(only_b, only_a + only_b).pvalue) if only_a + only_b else 1.0
```

```python
def average_surprise(net: Writer, texts: list[str]) -> float:
    return (surprises(net, texts).sum() / sum(len(t.split()) - 1 for t in texts)).item()
```

| File | What is in it |
| --- | --- |
| [exam.py](exam.py) | An exam for real little language models, with PyTorch and SciPy: choosing the likelier sentence, and writing freely. |
| [demo.py](demo.py) | Follows three story writers of different sizes into an exam. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_exam.py](test_exam.py) | Tests of the exam for language models. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| One single mark for everything | Behind 71%, there may be one hundred in one thing, and less than guessing in another |
| Concluding from choosing to writing | Recognising is easier than doing it yourself |
| Texts of different lengths | The longer one is always more surprising. Change only one word, or divide by the length. |

## When to use it, and when not

- **Yes:** For comparing models, and after each change to one's own
- **No:** In place of trying it out with real people

## Try it yourself

1. There are two choices. What does pure guessing get?

   <details><summary>Answer</summary>

   50%.

   </details>

2. Two models differ in 4 questions, and the big one is right in all 4. How likely is that by luck?

   <details><summary>Answer</summary>

   2 · (1/2)⁴ = 12.5%.

   </details>

3. A model has 42% in one ability. What does that mean?

   <details><summary>Answer</summary>

   It is worse than guessing: it has got into a wrong habit.

   </details>

## Sources

- Warstadt and others, *BLiMP: The Benchmark of Linguistic Minimal Pairs*, 2020; McNemar, *Note on the Sampling Error of the Difference Between Correlated Proportions*, 1947.

## The same, written in another way

- [17-measuring-language-models-v1](../17-measuring-language-models-v1): by hand

---

Large language models. [All projects](../../index.md)
