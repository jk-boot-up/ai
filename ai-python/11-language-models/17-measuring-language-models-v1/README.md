# Measuring Language Models

**Eighty percent right! Is that good? It depends on how much was luck, how many questions there were, and whether the exam was in the textbook.**

![like in chess](docs/images/people-compare.svg)

Every week, a new model claims to be the best. Usually, a number is given as proof. But numbers can deceive.

Here, you become an examiner. You learn what counts as right, how to take luck out, how sure one can be, how to unmask cheaters, and how people decide in comparisons who is the best.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **benchmark** | a fixed exam for models |
| **exact match** | right only if every letter is right |
| **confidence interval** | between which two values the real ability lies |
| **contamination** | the exam was in the training texts |
| **arena** | people compare the answers of two models |
| **position bias** | a judge likes whatever comes first |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to mark n answers | O(n) | O(n) | O(n) |
| Questions needed to see a difference of d | O(1 / d²) | O(1 / d²) | O(1 / d²): half the difference needs four times as many |
| Time for the ladder, m models, g games | O(g + rounds · m²) | the same | the same |

## The code

From [exam.py](exam.py):

```python
def tidy(answer: str) -> str:
    """Capital letters, signs and small words do not matter."""
    return " ".join(w for w in re.findall(r"[a-z0-9]+", answer.lower()) if w not in SMALL_WORDS)
```

```python
def fair(answer: str, right: list[str]) -> bool:
    """Right, if it is one of the accepted answers after tidying up."""
    return tidy(answer) in {tidy(r) for r in right}
```

```python
def overlap(answer: str, right: str) -> float:
    """For long answers: how many words do both have in common? (F1)"""
    a, b = tidy(answer).split(), tidy(right).split()
    both = sum(min(a.count(w), b.count(w)) for w in set(a))
    return 2 * both / (len(a) + len(b)) if both else 0.0
```

```python
def without_luck(share: float, choices: int) -> float:
    """0 for pure guessing, and 1 for everything right."""
    return (share - 1 / choices) / (1 - 1 / choices)
```

```python
def span(right: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Between which two values does the real ability lie, with 95% certainty? (Wilson)"""
    p = right / n
    middle, wide = p + z * z / (2 * n), z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (middle - wide) / (1 + z * z / n), (middle + wide) / (1 + z * z / n)
```

```python
def really_better(a: np.ndarray, b: np.ndarray, times: int = 5000, seed: int = 0) -> float:
    """Both had the same questions. How often would b win, if the questions had been drawn differently?"""
    i = np.random.default_rng(seed).integers(0, len(a), (times, len(a)))
    d = b.astype(float) - a
    return float((d[i].sum(1) > 0).mean())
```

```python
def answers(ability: float, difficulty: np.ndarray, seed: int, known: np.ndarray | None = None) -> np.ndarray:
    """A made-up model takes the exam. Questions that it already `known` from its training are always right."""
    got = np.random.default_rng(seed).random(len(difficulty)) < 1 / (1 + np.exp(difficulty - ability))
    return got | known if known is not None else got
```

```python
def arena(strength: dict[str, float], n: int, first_bonus: float = 0.0, seed: int = 0) -> list[tuple[str, str]]:
    """Plays games between models whose real strength we know. With `first_bonus`, the judge likes what comes first."""
    r, names, out = np.random.default_rng(seed), list(strength), []
    for _ in range(n):
        a, b = r.choice(names, 2, replace=False)
        p = 1 / (1 + 10 ** ((strength[b] - strength[a] - first_bonus) / 400))
        out.append((str(a), str(b)) if r.random() < p else (str(b), str(a)))
    return out
```

```python
def ladder(games: list[tuple[str, str]], rounds: int = 200) -> dict[str, float]:
    """People compare two answers each time (winner, loser). Finds points for all, so that the results become as likely as possible. The average is 1000."""
    names = sorted({n for g in games for n in g})
    at = {n: i for i, n in enumerate(names)}
    won = np.zeros((len(names), len(names)))
    for w, lost in games:
        won[at[w], at[lost]] += 1
    played, s = won + won.T, np.ones(len(names))
    for _ in range(rounds):                              # Bradley and Terry
        s = (won.sum(1) + 0.1) / ((played / (s[:, None] + s)).sum(1) + 0.1 / s.mean())
        s /= np.exp(np.log(s).mean())
    return {n: float(1000 + 400 * np.log10(s[i])) for n, i in at.items()}
```

| File | What is in it |
| --- | --- |
| [exam.py](exam.py) | A fair exam for a model, by hand: what counts as right, how much is luck, and who is really better. |
| [demo.py](demo.py) | Follows a few models into an exam, and an examiner who is learning, too. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_exam.py](test_exam.py) | Tests of the examiner. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Saying only the percentage | Always say how many questions there were, and how often guessing would be right |
| Counting form instead of content | Paris and: it is Paris, are the same answer |
| Using an exam that is on the internet | Keep some questions of your own secret |

## When to use it, and when not

- **Yes:** Before every decision for or against a model
- **No:** As the only measure: also try it with your own tasks

## Try it yourself

1. There are 2 choices, and 75% are right. How much is that without luck?

   <details><summary>Answer</summary>

   50%.

   </details>

2. Why is it not enough if 41 of 50 are right in place of 37?

   <details><summary>Answer</summary>

   With only 50 questions, that can easily be luck.

   </details>

3. How do you prevent a judge from always preferring the first answer?

   <details><summary>Answer</summary>

   Decide by dice which one comes first, or show both orders.

   </details>

## Sources

- Chiang and others, *Chatbot Arena*, 2024; Bradley and Terry, *Rank Analysis of Incomplete Block Designs*, 1952; Wilson, *Probable Inference*, 1927.

## The same, written in another way

- [17-measuring-language-models-v2](../17-measuring-language-models-v2): with the usual library

---

Large language models. [All projects](../../index.md)
