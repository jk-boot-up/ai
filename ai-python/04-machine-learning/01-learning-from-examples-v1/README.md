# Learning from Examples

**Two pupils learn which apples taste good. One learns by heart, one looks for a rule. An exam shows who understood it.**

![120 apples, 40 apples, 40 apples](docs/images/three-piles.svg)

Machine learning means: do not write the rule, but show examples, and let the computer find the rule. The great danger is that it learns the examples by heart and understands nothing.

That is why every project in this field keeps some examples back. A model is judged only by questions that it has never seen. This is the most important habit of all, and it is easy to break by accident.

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
| **training data** | the examples to learn from |
| **validation data** | the examples to choose with: which model, which settings |
| **test data** | the exam: used once, at the very end |
| **features** | what is known about each example, such as red and soft |
| **label** | the right answer |
| **generalise** | to do well on examples that were never seen |
| **data leak** | the exam questions were known before the exam |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n examples | O(n) by heart | O(c · n) for c candidate rules | O(c · n) |
| Time for one answer | O(1) | O(1) | O(1) |
| Space | a rule: one number | O(1) | by heart: O(n) |
| Mark on new examples | a good rule: as good as the data allow | a little below the mark on known ones | by heart: hardly better than guessing |

One apple in ten is a surprise, so no pupil can reach more than about 90% in the long run. The 98% of the exam was partly luck, because it had only 40 apples.

## The code

From [exam.py](exam.py):

```python
def split(examples: list[Example], rng: random.Random, train: float = 0.6, check: float = 0.2) -> tuple[list[Example], list[Example], list[Example]]:
    """Shuffles, and deals three piles: one to learn from, one to choose with, one for the exam."""
    mixed = examples[:]
    rng.shuffle(mixed)
    a = round(len(mixed) * train)
    b = a + round(len(mixed) * check)
    return mixed[:a], mixed[a:b], mixed[b:]
```

```python
@dataclass
class Memory:
    """Learns by heart. For an apple it has never seen, it says what is most common."""

    known: dict[tuple[float, float], bool] = field(default_factory=dict)
    usual: bool = False

    def learn(self, examples: list[Example]) -> Memory:
        self.known = {(e.red, e.soft): e.good for e in examples}
        self.usual = sum(e.good for e in examples) * 2 > len(examples)
        return self

    def guess(self, red: float, soft: float) -> bool:
        return self.known.get((red, soft), self.usual)
```

```python
@dataclass
class Rule:
    """Learns one number: by how much must an apple be more red than soft? O(candidates * examples)."""

    margin: float = 0.0

    def learn(self, examples: list[Example]) -> Rule:
        candidates = [m / 2 for m in range(-20, 21)]
        self.margin = max(candidates, key=lambda m: sum((e.red > e.soft + m) == e.good for e in examples))
        return self

    def guess(self, red: float, soft: float) -> bool:
        return red > soft + self.margin
```

```python
def mark(learner: Memory | Rule, examples: list[Example]) -> float:
    """The share of right answers."""
    return sum(learner.guess(e.red, e.soft) == e.good for e in examples) / len(examples)
```

| File | What is in it |
| --- | --- |
| [exam.py](exam.py) | Learning from examples, and an honest exam: splitting data, two learners, and their marks. |
| [demo.py](demo.py) | Follows two pupils who learn which apples taste good, and an exam that finds out who has understood it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_exam.py](test_exam.py) | Tests of the piles, the two learners and the marks. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Judging a model by the examples it has learned from | Keep examples back, always |
| Trying ten models on the exam and taking the best | Then the exam has become practice. Choose with the middle pile. |
| Splitting without shuffling | If the list is sorted, the exam contains only bad apples |
| The same apple twice, once in each pile | Remove doubles before you split |

## When to use it, and when not

- **Yes:** Every single project in machine learning
- **No:** Data that follow each other in time: there, learn from the past and test on the future, without shuffling

## Try it yourself

1. Why does Memo get 65%, and not 50%?

   <details><summary>Answer</summary>

   He says what is most common for every new apple, and more than half of the apples are bad.

   </details>

2. Could any pupil reach 100% on fresh apples?

   <details><summary>Answer</summary>

   No. One in ten is a surprise that nothing in the numbers explains.

   </details>

3. A teacher uses last year's exam as this year's. Which of the pupils profits?

   <details><summary>Answer</summary>

   Memo, if he has seen it. That is a data leak.

   </details>

## Sources

- The apples are made up.

## The same, written in another way

- [01-learning-from-examples-v2](../01-learning-from-examples-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
