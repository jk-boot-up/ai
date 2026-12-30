# Experiment Tracking

**Mia and Tom are looking for the best settings together. In the morning, everybody can see what the other one tried at night.**

![three places for Tom, but how far apart are they?](docs/images/the-best-three.svg)

Our notebook by hand was a simple file for one person. A finished tool keeps the attempts in a database, stores the models next to them, and shows everything on a page with charts that a whole team can open.

Here, two people try out twelve settings. You ask the notebook questions, almost as in ordinary language. And at the end, you do not take the winner, but the simplest attempt that is good enough.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 13 seconds and about 320 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **run** | one attempt, with everything that belongs to it |
| **parameter** | a setting that you have chosen |
| **metric** | a number that came out |
| **artifact** | a file that belongs to the attempt, such as the finished model |
| **one-standard-error rule** | take the simplest one that is hardly worse than the best |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to write down an attempt | O(1) | O(1) | O(1), next to the training itself |
| Time to ask n attempts a question | O(log n), with an index | O(n) | O(n) |
| Space for n attempts with models of size m | O(n · m) | O(n · m) | O(n · m), so clear them out now and then |

Everything stays on this computer, in one database file. If you want to look at the page with the charts, use the command under How to run. A team would put the same tool on a server that all of them can reach.

## The code

From [notebook.py](notebook.py):

```python
class Notebook:
    """One database file, and next to it a folder for the finished models."""

    def __init__(self, folder: Path) -> None:
        mlflow.set_tracking_uri(f"sqlite:///{folder / 'notebook.db'}")
        self.id = mlflow.create_experiment("ice cream", artifact_location=(folder / "models").as_uri())

    def attempt(self, x: np.ndarray, y: np.ndarray, bends: int, calm: float, who: str) -> str:
        """One attempt: five exams with different days, and everything about them is written down."""
        with mlflow.start_run(experiment_id=self.id, run_name=f"{bends} bends, calm {calm}") as r:
            mlflow.log_params({"bends": bends, "calm": calm})
            mlflow.set_tags({"who": who, "data": hashlib.sha256(x.tobytes() + y.tobytes()).hexdigest()[:8]})
            off = -cross_val_score(model(bends, calm), x, y, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_root_mean_squared_error")
            for i, o in enumerate(off):
                mlflow.log_metric("exam", float(o), step=i)                  # one point after the other, and the page makes a chart of them
            mlflow.log_metrics({"off": float(off.mean()), "spread": float(off.std())})
            m = model(bends, calm).fit(x, y)
            mlflow.log_dict({"weights": m[-1].coef_.tolist(), "start": float(m[-1].intercept_), "bends": bends}, "model.json")
            return r.info.run_id

    def table(self, question: str = "") -> pd.DataFrame:
        """Asks the notebook. The question is written almost like ordinary language."""
        t = mlflow.search_runs([self.id], filter_string=question, order_by=["metrics.off"])
        return t.rename(columns=lambda c: c.split(".")[-1])

    def fetch(self, run: str) -> dict:
        """Gets the finished model of an attempt out of the cupboard."""
        return mlflow.artifacts.load_dict(f"{mlflow.get_run(run).info.artifact_uri}/model.json")
```

```python
def attempt(self, x: np.ndarray, y: np.ndarray, bends: int, calm: float, who: str) -> str:
    """One attempt: five exams with different days, and everything about them is written down."""
    with mlflow.start_run(experiment_id=self.id, run_name=f"{bends} bends, calm {calm}") as r:
        mlflow.log_params({"bends": bends, "calm": calm})
        mlflow.set_tags({"who": who, "data": hashlib.sha256(x.tobytes() + y.tobytes()).hexdigest()[:8]})
        off = -cross_val_score(model(bends, calm), x, y, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_root_mean_squared_error")
        for i, o in enumerate(off):
            mlflow.log_metric("exam", float(o), step=i)                  # one point after the other, and the page makes a chart of them
        mlflow.log_metrics({"off": float(off.mean()), "spread": float(off.std())})
        m = model(bends, calm).fit(x, y)
        mlflow.log_dict({"weights": m[-1].coef_.tolist(), "start": float(m[-1].intercept_), "bends": bends}, "model.json")
        return r.info.run_id
```

```python
def table(self, question: str = "") -> pd.DataFrame:
    """Asks the notebook. The question is written almost like ordinary language."""
    t = mlflow.search_runs([self.id], filter_string=question, order_by=["metrics.off"])
    return t.rename(columns=lambda c: c.split(".")[-1])
```

```python
def fetch(self, run: str) -> dict:
    """Gets the finished model of an attempt out of the cupboard."""
    return mlflow.artifacts.load_dict(f"{mlflow.get_run(run).info.artifact_uri}/model.json")
```

```python
def good_enough(t: pd.DataFrame) -> pd.Series:
    """The simplest attempt that is hardly worse than the best one. Hardly means: less than its spread, shared among five exams."""
    best = t.iloc[0]
    close = t[t["off"] <= best["off"] + best["spread"] / np.sqrt(5)]
    return close.assign(n=close["bends"].astype(int)).sort_values(["n", "off"]).iloc[0]
```

```python
def predict(saved: dict, x: float) -> float:
    return saved["start"] + sum(w * x**i for i, w in enumerate(saved["weights"]))
```

| File | What is in it |
| --- | --- |
| [notebook.py](notebook.py) | Which settings gave that good result? A finished notebook with a page of charts, which a whole team can open. |
| [demo.py](demo.py) | Follows two people who are looking for the best settings together. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_notebook.py](test_notebook.py) | Tests of the notebook. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Simply taking the first one in the list | The first three are practically equal. Then take the simplest of them. |
| Changing the data in between | Write down a name for the data as well, or else you are comparing apples with pears |
| Writing passwords or private data into the notebook | Everybody in the team can read it |

## When to use it, and when not

- **Yes:** As soon as more than one person, or more than one evening, is involved
- **No:** For three quick attempts that you will have forgotten tomorrow anyway

## Try it yourself

1. The best attempt is off by 8.25, and another one by 8.38. Is the first one better?

   <details><summary>Answer</summary>

   You cannot say that. The five exams of the first one alone differ by 0.71.

   </details>

2. How do you ask for all the attempts by Mia that were off by more than 12?

   <details><summary>Answer</summary>

   tags.who = 'Mia' and metrics.off > 12

   </details>

3. Why is the finished model kept with the attempt?

   <details><summary>Answer</summary>

   So that you can use exactly this one, without training it again.

   </details>

## Sources

- Zaharia and others, *Accelerating the Machine Learning Lifecycle with MLflow*, 2018; Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, on the one-standard-error rule.

## The same, written in another way

- [01-experiment-tracking-v1](../01-experiment-tracking-v1): by hand

---

Running AI for real. [All projects](../../index.md)
