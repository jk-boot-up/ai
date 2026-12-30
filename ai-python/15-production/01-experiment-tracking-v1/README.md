# Experiment Tracking

**Yesterday, the model was better than ever. Today, nobody knows which settings it had. A notebook would have helped, one that writes by itself.**

![one line for every attempt, good or bad](docs/images/it-writes-by-itself.svg)

Whoever trains models tries out many things. After forty attempts, nobody remembers which settings belonged to the best one, or whether the data were still the same.

Here, you build a notebook that writes down everything by itself: settings, data and result. With it, you can repeat every attempt exactly, and tell skill from luck.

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
| **run** | one attempt, with its settings and its result |
| **hyperparameter** | a setting that you choose before the training |
| **seed** | the number from which all the random choices follow |
| **hash** | a fingerprint of the data |
| **reproducibility** | doing it again gives the same result |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to write down one run | O(1), and the training | the same | the same |
| Time to find the best of n runs | O(n · log n) | O(n · log n) | O(n · log n) |
| Space | O(n) | O(n) | O(n) |

## The code

From [notebook.py](notebook.py):

```python
def bakery(n: int = 120, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """How warm it was, and how much ice cream was sold. A curve, and some chance."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n)
    return x, 50 + 30 * x + 25 * np.sin(3 * x) + rng.normal(0, 8, n)
```

```python
def fingerprint(*data: np.ndarray) -> str:
    """A short name for the data. If a single number changes, the name is completely different."""
    return hashlib.sha256(b"".join(np.ascontiguousarray(d).tobytes() for d in data)).hexdigest()[:8]
```

```python
def train(x: np.ndarray, y: np.ndarray, settings: dict) -> float:
    """Fits a curve, and says by how much it is off for days it has not seen."""
    order = np.random.default_rng(settings["seed"]).permutation(len(x))
    learn, check = order[: len(x) * 2 // 3], order[len(x) * 2 // 3:]
    table = np.vander(x, settings["bends"] + 1)
    a = table[learn]
    w = np.linalg.solve(a.T @ a + settings["calm"] * np.eye(a.shape[1]), a.T @ y[learn])
    return float(np.sqrt(np.mean((table[check] @ w - y[check]) ** 2)))
```

```python
class Notebook:
    """One line for each attempt, in a simple file. Lines are only ever added, and never changed."""

    def __init__(self, file: Path) -> None:
        self.file = file

    def run(self, x: np.ndarray, y: np.ndarray, **settings) -> dict:
        """Trains, and writes down everything needed to do it again. Nobody has to remember to do so."""
        entry = {"run": len(self.read()) + 1, "settings": settings, "data": fingerprint(x, y), "off": train(x, y, settings)}
        with self.file.open("a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry

    def read(self) -> list[dict]:
        return [json.loads(line) for line in self.file.read_text().splitlines()] if self.file.exists() else []

    def best(self, n: int = 1) -> list[dict]:
        return sorted(self.read(), key=lambda e: e["off"])[:n]

    def again(self, run: int, x: np.ndarray, y: np.ndarray) -> tuple[bool, float]:
        """Repeats an old attempt. Is it still the same data, and what comes out?"""
        entry = next(e for e in self.read() if e["run"] == run)
        return entry["data"] == fingerprint(x, y), train(x, y, entry["settings"])
```

```python
def run(self, x: np.ndarray, y: np.ndarray, **settings) -> dict:
    """Trains, and writes down everything needed to do it again. Nobody has to remember to do so."""
    entry = {"run": len(self.read()) + 1, "settings": settings, "data": fingerprint(x, y), "off": train(x, y, settings)}
    with self.file.open("a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry
```

```python
def best(self, n: int = 1) -> list[dict]:
    return sorted(self.read(), key=lambda e: e["off"])[:n]
```

```python
def again(self, run: int, x: np.ndarray, y: np.ndarray) -> tuple[bool, float]:
    """Repeats an old attempt. Is it still the same data, and what comes out?"""
    entry = next(e for e in self.read() if e["run"] == run)
    return entry["data"] == fingerprint(x, y), train(x, y, entry["settings"])
```

```python
def different(a: dict, b: dict) -> dict[str, tuple]:
    """What is not the same in two attempts?"""
    return {k: (a["settings"].get(k), b["settings"].get(k)) for k in sorted(a["settings"] | b["settings"]) if a["settings"].get(k) != b["settings"].get(k)}
```

```python
def by_setting(entries: list[dict], name: str) -> dict:
    """The average for each value of a setting, and how much luck is in it: the best and the worst."""
    out: dict = {}
    for e in entries:
        out.setdefault(e["settings"][name], []).append(e["off"])
    return {k: (float(np.mean(v)), min(v), max(v)) for k, v in sorted(out.items())}
```

| File | What is in it |
| --- | --- |
| [notebook.py](notebook.py) | Which settings gave that good result? A notebook that writes everything down by itself. |
| [demo.py](demo.py) | Follows a good result that nobody could repeat, and a notebook that helps. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_notebook.py](test_notebook.py) | Tests of the notebook. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only writing down the good attempts | Then nobody knows how many bad ones there were, and how much luck was involved |
| Writing it down by hand | On the day when it matters, you forget it. Let the program do it. |
| Not noting the data | The same settings with different data give a different result |

## When to use it, and when not

- **Yes:** From the very first attempt on, even if you work alone
- **No:** There is no reason to do without it. For a single attempt, one line is enough.

## Try it yourself

1. You try 4 bends, 2 kinds of calm and 5 seeds. How many attempts are there?

   <details><summary>Answer</summary>

   40.

   </details>

2. Why is a fingerprint better than the name of the file?

   <details><summary>Answer</summary>

   The file can be changed and keep its name. The fingerprint changes as soon as one number does.

   </details>

3. The three best runs all have the same seed. What does that tell you?

   <details><summary>Answer</summary>

   With this seed, the check happened to be easy. So a good part of it was luck.

   </details>

## Sources

- Sculley and others, *Hidden Technical Debt in Machine Learning Systems*, 2015; Bouthillier and others, *Accounting for Variance in Machine Learning Benchmarks*, 2021.

## The same, written in another way

- 01-experiment-tracking-v2: with the usual library, not written yet

---

Running AI for real. [All projects](../../index.md)
