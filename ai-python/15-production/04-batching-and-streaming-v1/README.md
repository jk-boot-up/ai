# Batching and Streaming

**Two hundred people want to talk to one model. If they queue up, the last one waits for more than two minutes. With moving stairs, everybody gets on at once.**

> **Needs a bigger machine.** Real servers with moving stairs need a graphics chip, often with 24 GB or more. For a single person, a small model on an ordinary computer is enough.

![on and off, after every word](docs/images/the-moving-stairs.svg)

A graphics chip can write for many people at the same time, and that takes hardly any longer than for one. So how do you bring visitors together who arrive at different times, and whose answers have different lengths?

Here, you build three ways, and compare them on a clock that is calculated: one after the other, like a bus, and like moving stairs.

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
| **batching** | working on several questions at the same time |
| **continuous batching** | getting on and off is possible after every word |
| **streaming** | showing each word as soon as it is there |
| **throughput** | how many words are written per second, for everybody together |
| **latency** | how long one visitor has to wait |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Steps for n answers with w words, s seats | O(n · w / s) | O(n · w / s) | O(n · w), one after the other |
| Wait for the first word | one step | a few steps | the whole queue |
| Space on the chip | O(s · w) | O(s · w) | O(s · w) |

The time is calculated, not measured: one step takes 20 thousandths of a second, and one more for each person on board. So everybody gets the same numbers.

## The code

From [counter.py](counter.py):

```python
@dataclass
class Visitor:
    came: float                # when the question arrives, in thousandths of a second
    words: int                 # how many words the answer will have: nobody knows this beforehand
    first: float = 0.0         # when the first word was there
    done: float = 0.0
```

```python
def visitors(n: int = 200, per_second: float = 4, seed: int = 0) -> list[Visitor]:
    """They come whenever they like. Most answers are short, and a few are very long."""
    rng = np.random.default_rng(seed)
    came = np.cumsum(rng.exponential(1000 / per_second, n))
    return [Visitor(float(t), int(w)) for t, w in zip(came, np.clip(rng.lognormal(3.5, 0.9, n), 5, 400), strict=True)]
```

```python
def one_by_one(line: list[Visitor]) -> list[Visitor]:
    """Everybody waits until the one in front has been served completely."""
    now = 0.0
    for v in line:
        now = max(now, v.came)
        v.first = now + START + EACH
        v.done = now = now + v.words * (START + EACH)
    return line
```

```python
def full_bus(line: list[Visitor], seats: int = 16) -> list[Visitor]:
    """Takes along whoever is waiting. But nobody gets on or off until the longest answer is finished."""
    now, i = 0.0, 0
    while i < len(line):
        now = max(now, line[i].came)
        group = [v for v in line[i:i + seats] if v.came <= now]
        step = START + EACH * len(group)
        for v in group:
            v.first, v.done = now + step, now + step * v.words
        now += step * max(v.words for v in group)
        i += len(group)
    return line
```

```python
def moving_stairs(line: list[Visitor], seats: int = 16) -> list[Visitor]:
    """After every word, whoever has finished gets off, and the next one gets on."""
    now, i, on = 0.0, 0, []
    while i < len(line) or on:
        if not on:
            now = max(now, line[i].came)
        while i < len(line) and len(on) < seats and line[i].came <= now:
            on.append([line[i], 0])
            i += 1
        now += START + EACH * len(on)
        for pair in on:
            pair[1] += 1
            if pair[1] == 1:
                pair[0].first = now
            if pair[1] == pair[0].words:
                pair[0].done = now
        on = [p for p in on if p[1] < p[0].words]
    return line
```

```python
def report(line: list[Visitor]) -> dict[str, float]:
    """All in seconds: until the first word, until the last word, and for the unluckiest one in twenty. And words per second in total."""
    first = np.array([v.first - v.came for v in line]) / 1000
    done = np.array([v.done - v.came for v in line]) / 1000
    span = (max(v.done for v in line) - line[0].came) / 1000
    return {"first": float(first.mean()), "last": float(done.mean()), "unlucky": float(np.quantile(first, 0.95)), "speed": sum(v.words for v in line) / span}
```

| File | What is in it |
| --- | --- |
| [counter.py](counter.py) | Many visitors at the same time: a graphics chip as a bus, on a clock that is calculated. |
| [demo.py](demo.py) | Follows two hundred visitors who all want to talk to the same model. |
| [test_counter.py](test_counter.py) | Tests of the counter. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the words per second | The visitor feels the wait for the first word |
| Taking on as many as possible | Each one on board needs memory. If there is too little, everything comes to a halt. |
| Testing with only one visitor | Alone, all ways are equally good. The difference only shows in a crowd. |

## When to use it, and when not

- **Yes:** As soon as more than one person uses a model at the same time
- **No:** For work at night where nobody is waiting: there, the bus is fine, and simpler

## Try it yourself

1. One step for 1 person takes 21, and for 16 people 36. How much does a word for one person cost in each case?

   <details><summary>Answer</summary>

   21, and a little more than 2.

   </details>

2. In a bus, there are answers with 5 and with 400 words. When can the first one get off?

   <details><summary>Answer</summary>

   In our bus, only when the longest one has finished. For 395 words, the seat is empty.

   </details>

3. Why does streaming not make anything quicker?

   <details><summary>Answer</summary>

   The last word comes at the same time. But you can begin to read much earlier.

   </details>

## Sources

- Yu and others, *Orca: A Distributed Serving System for Transformer-Based Generative Models*, 2022; Kwon and others, *Efficient Memory Management for Large Language Model Serving*, 2023.

## The same, written in another way

- 04-batching-and-streaming-v2: with the usual library, not written yet

---

Running AI for real. [All projects](../../index.md)
