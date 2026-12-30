# Saving Calls

**In the evening, the library switches off its computer. In the morning, it still knows every answer. And twenty people who ask at once are served with one single call.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![the more is saved, the more goes wrong](docs/images/how-strict-should-it-be.svg)

Our memory by hand was in the program, and gone as soon as it was switched off. In practice, it has to survive a restart, it has to cope with a crowd, and it should notice when two questions mean the same.

Here, the answers go into a small database, and a real model compares the questions by meaning. You look for the point at which saving turns into misleading people, and build in a second look.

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
| **persistent cache** | a memory that is still there after a restart |
| **semantic cache** | also takes the answer to a question that means the same |
| **cache stampede** | many ask for the same new thing at the same moment |
| **threshold** | from which similarity on two questions count as the same |
| **false hit** | an answer to a different question |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, if exactly the same question is known | O(log n) | O(log n) | O(log n) |
| Time to look for a similar one among n | O(n) | O(n) | O(n) |
| Paid calls for k people who ask at once | one | one | k, without waiting |

The paid model is only a stand-in that counts. The comparison by meaning and the second look really come from two small open models, and are kept in the file answers.json.

## The code

From [cache.py](cache.py):

```python
class Shop:
    """Stands in for a paid model: knows every answer, takes a moment, and counts."""

    def __init__(self, pause: float = 0) -> None:
        self.calls, self.pause, self.meaning = 0, pause, dict(ALL)

    def __call__(self, question: str) -> str:
        self.calls += 1
        time.sleep(self.pause)
        return self.meaning[question]
```

```python
class Cache:
    """Questions, places and answers in one file. It survives a restart, and several programs can share it."""

    def __init__(self, file: Path | str, model: Callable[[str], str], limit: float = 1.0, sure: Callable[[str, str], bool] | None = None) -> None:
        self.db = sqlite3.connect(file, check_same_thread=False)
        self.db.execute("create table if not exists answers (question text primary key, place blob, answer text)")
        self.model, self.limit, self.sure, self.lock, self.busy = model, limit, sure, threading.Lock(), {}

    def nearest(self, question: str) -> tuple[float, str, str] | None:
        """The most similar question that already has an answer."""
        rows = self.db.execute("select question, place, answer from answers").fetchall()
        if not rows:
            return None
        near = np.array([np.frombuffer(p) for _, p, _ in rows]) @ places([question])[0]
        i = int(near.argmax())
        return float(near[i]), rows[i][0], rows[i][2]

    def ask(self, question: str) -> str:
        with self.lock:
            known = self.db.execute("select answer from answers where question = ?", (question,)).fetchone()
            if known:
                return known[0]
            if self.limit < 1 and (n := self.nearest(question)) and n[0] >= self.limit and (self.sure is None or self.sure(question, n[1])):
                return n[2]
            waiting = self.busy.setdefault(question, threading.Lock())
        with waiting:  # if somebody is asking the same thing right now, wait for their answer
            with self.lock:
                known = self.db.execute("select answer from answers where question = ?", (question,)).fetchone()
            if known:
                return known[0]
            answer = self.model(question)
            with self.lock:
                self.db.execute("insert or replace into answers values (?, ?, ?)", (question, places([question])[0].tobytes(), answer))
                self.db.commit()
                self.busy.pop(question, None)
            return answer
```

```python
def nearest(self, question: str) -> tuple[float, str, str] | None:
    """The most similar question that already has an answer."""
    rows = self.db.execute("select question, place, answer from answers").fetchall()
    if not rows:
        return None
    near = np.array([np.frombuffer(p) for _, p, _ in rows]) @ places([question])[0]
    i = int(near.argmax())
    return float(near[i]), rows[i][0], rows[i][2]
```

```python
def ask(self, question: str) -> str:
    with self.lock:
        known = self.db.execute("select answer from answers where question = ?", (question,)).fetchone()
        if known:
            return known[0]
        if self.limit < 1 and (n := self.nearest(question)) and n[0] >= self.limit and (self.sure is None or self.sure(question, n[1])):
            return n[2]
        waiting = self.busy.setdefault(question, threading.Lock())
    with waiting:  # if somebody is asking the same thing right now, wait for their answer
        with self.lock:
            known = self.db.execute("select answer from answers where question = ?", (question,)).fetchone()
        if known:
            return known[0]
        answer = self.model(question)
        with self.lock:
            self.db.execute("insert or replace into answers values (?, ?, ?)", (question, places([question])[0].tobytes(), answer))
            self.db.commit()
            self.busy.pop(question, None)
        return answer
```

```python
def really_the_same(a: str, b: str) -> bool:
    """Has a small free model at home check whether the paid one can be spared."""
    form = {"type": "object", "properties": {"same": {"enum": ["yes", "no"]}}, "required": ["same"]}
    task = f"Two people ask at the counter of a library.\nFirst: {a}\nSecond: {b}\nWould both be satisfied with exactly the same answer?"
    return json.loads(text(task, "", 20, form))["same"] == "yes"
```

```python
def day(limit: float, sure: Callable[[str, str], bool] | None = None) -> tuple[int, int]:
    """Everybody asks once, mixed up. How many calls were paid for, and how many answers are wrong?"""
    shop = Shop()
    c = Cache(":memory:", shop, limit, sure)
    order = np.random.default_rng(0).permutation(len(ALL))
    wrong = sum(c.ask(ALL[i][0]) != ALL[i][1] for i in order)
    return shop.calls, wrong
```

```python
def crowd(file: Path | str, people: int = 20) -> int:
    """Twenty people ask the same thing at the same moment. How often is the model called?"""
    shop = Shop(0.05)
    c = Cache(file, shop)
    threads = [threading.Thread(target=c.ask, args=(ALL[0][0],)) for _ in range(people)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return shop.calls
```

| File | What is in it |
| --- | --- |
| [cache.py](cache.py) | Not paying twice for the same question: a memory in a small database, which searches by meaning. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows the counter of a library with a memory that survives the night. |
| [test_cache.py](test_cache.py) | Tests of the memory. They use the recorded answers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Choosing the limit by feeling | Collect pairs of real questions, and count the wrong answers for several limits |
| Letting everybody ask at once | If something new becomes popular, a hundred calls are made for one answer. Let the others wait. |
| Keeping private answers for everybody | Each person needs their own memory for what concerns only them |

## When to use it, and when not

- **Yes:** If the same questions come again and again, from many people
- **No:** If a wrong answer costs more than a hundred saved calls

## Try it yourself

1. With a limit of 0.5, there are 13 calls for 24 questions, and 2 wrong answers. How many calls were saved?

   <details><summary>Answer</summary>

   11.

   </details>

2. Why do the other 19 people have to wait for a moment?

   <details><summary>Answer</summary>

   Somebody is already fetching the answer. Whoever waits gets it for free.

   </details>

3. Why does the second look cost nothing here?

   <details><summary>Answer</summary>

   A small model at home does it. Only the large one has to be paid for.

   </details>

## Sources

- Bang, *GPTCache: An Open-Source Semantic Cache for LLM Applications*, 2023; Vattani and others, *Optimal Probabilistic Cache Stampede Prevention*, 2015.

## The same, written in another way

- [12-saving-calls-v1](../12-saving-calls-v1): by hand

---

Building with models. [All projects](../../index.md)
