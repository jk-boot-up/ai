# Evaluation

**You have changed something, tried three questions, and it feels better. But is it? A feeling is not proof.**

![only the differences count](docs/images/the-same-questions-for-both.svg)

Whoever builds with models changes something every day: a sentence in the instructions, the model, the search. Each time, the question is whether it has become better. Without an exam, you are groping in the dark.

Here, you build such an exam by hand. You learn to tell progress from luck, to find what has become worse, and to choose a reliable examiner.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **evaluation set** | fixed questions whose right answers are known |
| **paired comparison** | both versions answer the same questions |
| **significance** | how unlikely it is that it was only luck |
| **confidence interval** | between which two values the truth probably lies |
| **regression** | something that used to work, and has now become worse |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for an exam with n questions | O(n) calls | O(n) | O(n) |
| Time to draw it again r times | O(r · n) | O(r · n) | O(r · n) |
| Questions needed to be sure | a large difference: about 40 | a few hundred | a tiny difference: many thousands |

The two versions are simulated here, so that we know which one is really better. In real life, nobody knows that, and that is exactly why the exam is needed.

## The code

From [exam.py](exam.py):

```python
def sit(skill: dict[str, float], n: int, seed: int = 0, version: int = 0) -> np.ndarray:
    """One version sits an exam with n questions. Some questions are hard for everybody: that part is the same for both versions."""
    hard = np.random.default_rng(seed).random(n)
    own = np.random.default_rng([seed, version + 1]).random(n)
    which = np.array([skill[SUBJECTS[i % len(SUBJECTS)]] for i in range(n)])
    return np.where(np.arange(n) % 5 < 3, hard, own) < which
```

```python
def misled(n: int, times: int = 2000) -> float:
    """How often does the new version, which really is better, not come out ahead in an exam with n questions?"""
    return float(np.mean([sit(NEW, n, s, 1).sum() <= sit(OLD, n, s, 0).sum() for s in range(times)]))
```

```python
def only_one(a: np.ndarray, b: np.ndarray) -> tuple[int, int]:
    """Questions that only the old one got right, and those that only the new one did. The others say nothing about the difference."""
    return int((a & ~b).sum()), int((b & ~a).sum())
```

```python
def luck(a: np.ndarray, b: np.ndarray, times: int = 10_000, seed: int = 0) -> float:
    """If both were equally good, how often would a coin make a difference as large as this one?"""
    lost, won = only_one(a, b)
    heads = np.random.default_rng(seed).binomial(lost + won, 0.5, times)
    return float((np.abs(2 * heads - lost - won) >= abs(won - lost)).mean())
```

```python
def between(a: np.ndarray, b: np.ndarray, times: int = 5000, seed: int = 0) -> tuple[float, float]:
    """Draws the exam again and again from its own questions. Where do 95 of 100 differences lie?"""
    d = b.astype(float) - a
    rng = np.random.default_rng(seed)
    low, high = np.quantile(d[rng.integers(len(d), size=(times, len(d)))].mean(1), [0.025, 0.975])
    return float(low), float(high)
```

```python
def by_subject(right: np.ndarray) -> dict[str, float]:
    return {s: float(right[i::len(SUBJECTS)].mean()) for i, s in enumerate(SUBJECTS)}
```

```python
def exactly(want: str, got: str) -> bool:
    return want == got
```

```python
def contains(want: str, got: str) -> bool:
    return want.lower() in got.lower()
```

```python
def careful(want: str, got: str) -> bool:
    """Compares whole words, reads numbers as numbers, and watches out for a not."""
    def clean(t: str) -> list[str]:
        out = [NUMBERS.get(w, w) for w in re.findall(r"\d+(?:\.\d+)?|[a-z]+", t.lower())]
        return [f"{float(w):g}" if w[0].isdigit() else w for w in out]
    a, b = clean(want), clean(got)
    return any(b[i:i + len(a)] == a and "not" not in b[max(0, i - 2):i] for i in range(len(b)))
```

```python
def agrees(examiner) -> int:
    """How often does the examiner say the same as a person?"""
    return sum(examiner(want, got) == person for want, got, person in ANSWERS)
```

```python
def best_of(tries: int, n: int = 200, seed: int = 0) -> tuple[float, float]:
    """Many changes that change nothing at all. The best one looks good in the exam. And in a fresh exam?"""
    rng = np.random.default_rng(seed)
    first, fresh = (rng.random((tries, n)) < 0.7).mean(1), (rng.random((tries, n)) < 0.7).mean(1)
    return float(first.max()), float(fresh[first.argmax()])
```

| File | What is in it |
| --- | --- |
| [exam.py](exam.py) | Knowing whether a change made it better: an exam, a look at luck, and an examiner. |
| [demo.py](demo.py) | Follows a change to a help desk, from a good feeling to a well-founded decision. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_exam.py](test_exam.py) | Tests of the exam. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trying three questions and being happy | Three questions say almost nothing |
| Looking only at the average | One subject can get much worse, while all the others are improving |
| Always using the same exam | After many attempts, you have chosen what fits the exam by chance. Keep a second one in the drawer. |

## When to use it, and when not

- **Yes:** Before every change that customers will notice
- **No:** Never do without it. But begin small: thirty good questions today are better than a thousand next year.

## Try it yourself

1. Only the new version is right 12 times, and only the old one 11 times. Is it better?

   <details><summary>Answer</summary>

   That cannot be said. With a coin, it would look very similar.

   </details>

2. Why do questions that both get right not count?

   <details><summary>Answer</summary>

   They say nothing about which one is better.

   </details>

3. 50 changes are tried in the same exam. Why is the best one suspicious?

   <details><summary>Answer</summary>

   With so many attempts, one of them is lucky, even if none of them does anything.

   </details>

## Sources

- McNemar, *Note on the Sampling Error of the Difference Between Correlated Proportions*, 1947; Efron and Tibshirani, *An Introduction to the Bootstrap*, 1993.

## The same, written in another way

- 11-evaluation-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
