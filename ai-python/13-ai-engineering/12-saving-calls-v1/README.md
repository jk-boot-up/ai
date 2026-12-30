# Saving Calls

**At the counter, forty people ask about the opening hours. Nobody would look them up forty times. So why should a program pay for the same answer again and again?**

![six calls saved, and 88 people misled](docs/images/when-saving-becomes-a-mistake.svg)

Each question to a paid model costs money and time. But people often ask the same things. A memory in front of the model gives the answer that is already known.

Here, you build three such memories, from very strict to rather generous, and see when a saving becomes a mistake. The model is only a stand-in, so nothing is paid and nothing has to be downloaded.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **cache** | a memory for answers that have already been paid for |
| **cache hit** | the answer was already there |
| **semantic cache** | also takes the answer to a similar question |
| **time to live** | how long an answer may be used |
| **prompt caching** | the same beginning of many questions is only paid in full once |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a question, m answers remembered | O(1), letter by letter | O(1) | O(m), if similar ones are searched for |
| Space | O(m) | O(m) | O(m) |
| Calls for n questions | one, if all are the same | one for each different question | n, if all are different |

The prices are only an example: a remembered beginning costs a tenth here. Look up what your service really charges.

## The code

From [memory.py](memory.py):

```python
def tidy(question: str) -> str:
    """Capitals, signs and double spaces do not change a question."""
    return " ".join(re.findall(r"[a-z0-9]+", question.lower()))
```

```python
class Model:
    """Stands in for a paid model: it always understands, but each call costs something."""

    def __init__(self) -> None:
        self.calls, self.hours = 0, "nine to six"

    def ask(self, question: str) -> str:
        self.calls += 1
        want = MEANING[tidy(question)]
        return f"hours: {self.hours}" if want == "hours" else want
```

```python
def day(n: int = 1000, seed: int = 0) -> list[str]:
    """A day at the counter. A few questions are asked all the time, and each person writes a little differently."""
    rng, wants = np.random.default_rng(seed), list(ASKED)
    often = 1 / np.arange(1, len(wants) + 1)
    out = []
    for w in rng.choice(len(wants), n, p=often / often.sum()):
        q = ASKED[wants[w]][rng.integers(4)]
        q = [q, q.capitalize(), q.capitalize() + "?", q + " ?", q.upper(), q + "??"][rng.integers(6)]
        out.append(q)
    return out
```

```python
class Memory:
    """Remembers answers. The oldest unused one has to go when there is no more room, and after `keep` questions, an answer is too old."""

    def __init__(self, model: Model, key=str, room: int = 1000, keep: int | None = None) -> None:
        self.model, self.key, self.room, self.keep = model, key, room, keep
        self.known: OrderedDict[str, tuple[str, int]] = OrderedDict()
        self.now = 0

    def find(self, key: str) -> str | None:
        return key if key in self.known else None

    def ask(self, question: str) -> str:
        self.now += 1
        key = self.key(question)
        old = self.find(key)
        if old is not None:
            answer, when = self.known[old]
            if self.keep is None or self.now - when <= self.keep:
                self.known.move_to_end(old)
                return answer
            del self.known[old]
        answer = self.model.ask(question)
        self.known[key] = (answer, self.now)
        if len(self.known) > self.room:
            self.known.popitem(last=False)
        return answer
```

```python
def ask(self, question: str) -> str:
    self.calls += 1
    want = MEANING[tidy(question)]
    return f"hours: {self.hours}" if want == "hours" else want
```

```python
def alike(a: str, b: str) -> float:
    """How many of their words do two questions share? From zero to one."""
    x, y = set(a.split()), set(b.split())
    return len(x & y) / len(x | y)
```

```python
class Similar(Memory):
    """Also takes the answer to a similar question. If it is not strict enough, that goes wrong."""

    def __init__(self, model: Model, limit: float, **more) -> None:
        super().__init__(model, tidy, **more)
        self.limit = limit

    def find(self, key: str) -> str | None:
        best = max(self.known, key=lambda k: alike(k, key), default=None)
        return best if best is not None and alike(best, key) >= self.limit else None
```

```python
def wrong(memory: Memory, questions: list[str]) -> int:
    """Asks everything. How many answers belong to a different question?"""
    return sum(memory.ask(q).split(":")[0] != MEANING[tidy(q)] for q in questions)
```

```python
def price(questions: int, beginning: int, own: int, remembered: bool, share: float = 0.1) -> float:
    """The words that are paid for, if every question carries the same long beginning. Once remembered, it costs a tenth."""
    return questions * own + (beginning + (questions - 1) * beginning * share if remembered else questions * beginning)
```

| File | What is in it |
| --- | --- |
| [memory.py](memory.py) | Not paying twice for the same question: three memories in front of a model. |
| [demo.py](demo.py) | Follows a day at the counter of a library, where the same things are asked again and again. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_memory.py](test_memory.py) | Tests of the counter. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Remembering personal answers for everybody | What is on my account? must never be answered with the account of somebody else. Give each person a separate memory. |
| Being too generous with similar questions | Extend a book and return a book are similar, but not the same |
| Never throwing anything away | Prices and opening hours change. Every answer needs a last day of use. |

## When to use it, and when not

- **Yes:** When many people ask the same things: help desks, shops, public offices
- **No:** If each answer is meant to be new, such as a poem, or if it depends on the person

## Try it yourself

1. 1,000 questions lead to 40 calls. How many are saved?

   <details><summary>Answer</summary>

   96 out of 100.

   </details>

2. Two questions with 4 words each share 3 of them. How alike are they?

   <details><summary>Answer</summary>

   Three of five different words, so 0.6.

   </details>

3. Why should the part that is always the same stand at the beginning?

   <details><summary>Answer</summary>

   The service can only reuse the beginning up to the first difference.

   </details>

## Sources

- Bang, *GPTCache: An Open-Source Semantic Cache for LLM Applications*, 2023; Kwon and others, *Efficient Memory Management for Large Language Model Serving*, 2023.

## The same, written in another way

- 12-saving-calls-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
