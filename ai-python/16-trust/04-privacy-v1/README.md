# Privacy

**Crossing out the names is not enough. But there are ways of learning something about many people, without giving away anything about a single one.**

![slightly wrong for the town, but a shield for Ben](docs/images/a-little-noise.svg)

Doctors, banks and telephones know a lot about us. It would be useful to learn from it. But nobody should find out what is wrong with their neighbour.

Here, you see why crossed-out names do not protect anybody, and build three things that do: a little noise, a coin, and a model that travels in place of the data.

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
| **anonymisation** | removing whatever points to a person: harder than it sounds |
| **differential privacy** | the result looks almost the same, whether you are in it or not |
| **privacy budget** | how much may be given away in total: a small number is strict |
| **randomised response** | answering with a coin, so that no single answer can be trusted |
| **federated learning** | the model travels, and the data stay where they are |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a count with noise, n people | O(n) | O(n) | O(n) |
| Mistake with a privacy of e | O(1 / e) | O(1 / e) | O(1 / e), no matter how many people there are |
| Data that travel, r rounds, w weights, p places | O(r · w · p) | the same | the same |

All people and all hospitals here are invented by the program.

## The code

From [secret.py](secret.py):

```python
def village(n: int = 2000, seed: int = 0) -> dict[str, np.ndarray]:
    """What a doctor knows about the people of a small town."""
    rng = np.random.default_rng(seed)
    return {"postcode": rng.integers(0, 12, n), "born": rng.integers(1935, 2008, n), "woman": rng.integers(0, 2, n), "ill": rng.random(n) < 0.12}
```

```python
def unique(v: dict[str, np.ndarray], columns: list[str]) -> float:
    """How many people can be told apart by these columns alone, although no name is given?"""
    _, which, count = np.unique(np.column_stack([v[c] for c in columns]), axis=0, return_inverse=True, return_counts=True)
    return float((count[which.ravel()] == 1).mean())
```

```python
def coarse(v: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Rougher data: only the decade of birth, and larger districts."""
    return {**v, "born": v["born"] // 10, "postcode": v["postcode"] // 4}
```

```python
def with_noise(true: float, privacy: float, rng: np.random.Generator, reach: float = 1) -> float:
    """Adds chance to a count. One person can change it by `reach` at most, and the noise is just large enough to hide that."""
    return true + rng.laplace(0, reach / privacy)
```

```python
def guess_secret(privacy: float | None, times: int = 4000, seed: int = 0) -> float:
    """A spy knows everybody except Ben, and sees the count of the ill. How often do they guess right whether he is ill?"""
    rng = np.random.default_rng(seed)
    ben, others, right = rng.integers(0, 2, times), 240, 0
    for b in ben:
        seen = others + b if privacy is None else with_noise(others + b, privacy, rng)
        right += (seen > others + 0.5) == b
    return right / times
```

```python
def with_a_coin(truth: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Toss a coin. Heads: tell the truth. Tails: toss again, and say yes or no by that."""
    heads = rng.random(len(truth)) < 0.5
    return np.where(heads, truth, rng.random(len(truth)) < 0.5)
```

```python
def from_coins(answers: np.ndarray) -> float:
    """A quarter of all the answers is a yes from the second coin. Take it away, and double the rest."""
    return float(2 * (answers.mean() - 0.25))
```

```python
def hospital(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Each hospital has its own patients: ten measured values, and whether a treatment worked."""
    rng, way = np.random.default_rng(seed), np.random.default_rng(99).normal(0, 1, 10)
    x = rng.normal(0, 1, (n, 10)) + rng.normal(0, 0.5, 10)
    return x, (rng.random(n) < 1 / (1 + np.exp(-x @ way))).astype(float)
```

```python
def travel(places: list[tuple[np.ndarray, np.ndarray]], rounds: int = 15) -> np.ndarray:
    """The model travels, and the data stay at home. Each place practises a little, and only the weights are averaged."""
    w = np.zeros(places[0][0].shape[1])
    size = np.array([len(y) for _, y in places], float)
    for _ in range(rounds):
        w = np.average([practise(w, x, y) for x, y in places], axis=0, weights=size)
    return w
```

| File | What is in it |
| --- | --- |
| [secret.py](secret.py) | Learning from data without giving it away: noise, coins, and models that travel in place of the data. |
| [demo.py](demo.py) | Follows a secret through a small town, and looks for ways of keeping it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_secret.py](test_secret.py) | Tests of keeping secrets. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only crossing out the names | Birth date, postcode and sex are often enough to find somebody |
| Asking the same question again and again | The average of many noisy answers gives the truth away. So each question uses up a part of the budget. |
| Believing that a travelling model gives nothing away | The weights can also contain traces of the data. Add noise to them if it matters. |

## When to use it, and when not

- **Yes:** For health, money, places, and everything else that people do not want to see in the newspaper
- **No:** If you do not need the data at all: what was never collected cannot be stolen

## Try it yourself

1. 100 people answer with the coin, and nobody has done it. How many say yes on average?

   <details><summary>Answer</summary>

   25. They all come from the second coin.

   </details>

2. Why is noise worse for small groups?

   <details><summary>Answer</summary>

   The noise is always equally large. With 10 people, it matters a lot, and with 10,000 hardly at all.

   </details>

3. What does a hospital send away with federated learning?

   <details><summary>Answer</summary>

   Only the weights of the model, and no patient's data.

   </details>

## Sources

- Dwork and others, *Calibrating Noise to Sensitivity in Private Data Analysis*, 2006; Warner, *Randomized Response*, 1965; McMahan and others, *Communication-Efficient Learning of Deep Networks from Decentralized Data*, 2017.

## The same, written in another way

- 04-privacy-v2: with the usual library, not written yet

---

Trust and safety. [All projects](../../index.md)
