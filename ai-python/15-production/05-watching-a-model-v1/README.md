# Watching a Model

**The model has not changed. The program has not changed. And yet, it is suddenly wrong more often than right. What has happened? The world has changed.**

![the same people, but different habits](docs/images/the-silent-change.svg)

A model learns from the past. But customers get younger, prices rise, and habits change. No error message appears. The answers simply get worse.

Here, you build a guard who compares each week with the time of the training. You see what it notices, and what it cannot notice, and why it should not shout too often.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **data drift** | the questions change: different customers, different prices |
| **concept drift** | the questions look the same, but the right answers are different |
| **population stability index** | a number for how different two distributions are |
| **monitoring** | watching all the time, not only at the beginning |
| **retraining** | learning again with new examples |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to check n orders with c columns | O(n · c) | O(n · c) | O(n · c) |
| Space for m old orders | O(m · c) | O(m · c) | O(m · c) |
| Until it is noticed | at once, if the questions change | a few weeks | never, if nobody looks at the real outcomes |

The shoe shop and its customers are made by the program, so we know exactly when something changes.

## The code

From [guard.py](guard.py):

```python
def week(w: int, n: int = 500, seed: int = 0, younger: int = 20, different: int = 30) -> tuple[np.ndarray, np.ndarray]:
    """Orders of a shoe shop in one week, and which of them were sent back. From one week on, the customers are younger.
    From another one on, the same people behave differently: suddenly, even cheap shoes are sent back."""
    rng = np.random.default_rng([seed, w])
    x = rng.normal(0, 1, (n, 3))
    if w >= younger:
        x[:, 1] -= 1.2
    pull = 1.4 * x[:, 0] - 0.5 * x[:, 1] - 0.8 if w < different else -1.0 * x[:, 0] - 0.5 * x[:, 1] - 0.8
    return x, (rng.random(n) < 1 / (1 + np.exp(-pull))).astype(float)
```

```python
class Model:
    """A small model that guesses which parcels come back."""

    def learn(self, x: np.ndarray, y: np.ndarray, steps: int = 800, pace: float = 0.5) -> Model:
        self.w, self.b = np.zeros(x.shape[1]), 0.0
        for _ in range(steps):
            off = self.guess(x) - y
            self.w -= pace * x.T @ off / len(y)
            self.b -= pace * off.mean()
        return self

    def guess(self, x: np.ndarray) -> np.ndarray:
        return 1 / (1 + np.exp(-(x @ self.w + self.b)))

    def right(self, x: np.ndarray, y: np.ndarray) -> float:
        return float(((self.guess(x) > 0.5) == (y > 0.5)).mean())
```

```python
def right(self, x: np.ndarray, y: np.ndarray) -> float:
    return float(((self.guess(x) > 0.5) == (y > 0.5)).mean())
```

```python
def shift(before: np.ndarray, now: np.ndarray, boxes: int = 10) -> float:
    """How different are two lots of numbers? Both are put into ten boxes that used to be equally full. Zero means: nothing has changed."""
    edges = np.quantile(before, np.linspace(0, 1, boxes + 1)[1:-1])
    a = (np.bincount(np.searchsorted(edges, before), minlength=boxes) + 0.5) / (len(before) + boxes / 2)
    b = (np.bincount(np.searchsorted(edges, now), minlength=boxes) + 0.5) / (len(now) + boxes / 2)
    return float(((b - a) * np.log(b / a)).sum())
```

```python
class Guard:
    """Compares each week with the time in which the model has learned. It needs no right answers for that."""

    def __init__(self, x: np.ndarray, limit: float = 0.2) -> None:
        self.x, self.limit = x, limit

    def look(self, now: np.ndarray) -> dict[str, float]:
        return {name: shift(self.x[:, i], now[:, i]) for i, name in enumerate(NAMES)}

    def alarm(self, now: np.ndarray) -> list[str]:
        return [name for name, s in self.look(now).items() if s > self.limit]
```

```python
def look(self, now: np.ndarray) -> dict[str, float]:
    return {name: shift(self.x[:, i], now[:, i]) for i, name in enumerate(NAMES)}
```

```python
def alarm(self, now: np.ndarray) -> list[str]:
    return [name for name, s in self.look(now).items() if s > self.limit]
```

```python
def false_alarms(guard: Guard, n: int, weeks: int = 200) -> float:
    """Quiet weeks with only n orders each: how often does the guard shout although nothing has happened?"""
    return sum(bool(guard.alarm(week(0, n, seed=s + 1)[0])) for s in range(weeks)) / weeks
```

| File | What is in it |
| --- | --- |
| [guard.py](guard.py) | Noticing that the world has changed: a guard next to a model that still thinks it is last year. |
| [demo.py](demo.py) | Follows a model through a year in which the world changes twice. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_guard.py](test_guard.py) | Tests of the guard. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only checking whether the program is running | It runs perfectly, and gives wrong answers |
| Sounding the alarm at every little thing | After the tenth false alarm, nobody looks any more |
| Training anew without looking | Perhaps the data are simply broken. Then the new model learns the mistake. |

## When to use it, and when not

- **Yes:** For every model that is used for longer than a few weeks
- **No:** Never do without it. But with only a few cases a week, collect them for longer before you compare.

## Try it yourself

1. The guard finds nothing, but the model gets worse. What has changed?

   <details><summary>Answer</summary>

   Not the customers, but their behaviour. The same questions now have different answers.

   </details>

2. Why does it shout so often with only 30 orders?

   <details><summary>Answer</summary>

   In ten boxes, there are only three each. Chance alone makes large differences.

   </details>

3. Parcels come back after 3 weeks. How long does nobody notice a silent change, at least?

   <details><summary>Answer</summary>

   Three weeks. Until then, the right answers are missing.

   </details>

## Sources

- Gama and others, *A Survey on Concept Drift Adaptation*, 2014; Breck and others, *The ML Test Score*, 2017.

## The same, written in another way

- 05-watching-a-model-v2: with the usual library, not written yet

---

Running AI for real. [All projects](../../index.md)
