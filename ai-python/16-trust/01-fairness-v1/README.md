# Fairness

**Two people pay back their debts equally reliably. One of them gets the loan, and the other one does not. Nobody has told the model to do that.**

![the street gives it away](docs/images/just-leave-out-the-group.svg)

A bank lets a model decide on loans. It has learned from the decisions of its clerks, and with them, it has also learned their prejudices. Leaving out the group does not help, as you will see.

Here, you measure what is unfair, look for the cause, and compare several remedies. You also see that fairness can be measured in different ways, and that somebody has to decide which one should count.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **bias** | a model is systematically worse or stricter towards one group |
| **proxy** | a column that gives the group away, such as the postcode |
| **equal opportunity** | good payers have the same chance in all groups |
| **demographic parity** | in all groups, the same share gets a loan |
| **audit** | measuring for each group separately |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n people, c columns, r rounds | O(r · n · c) | the same | the same |
| Time to measure g groups | O(n · g) | O(n · g) | O(n · g) |
| Space | O(n · c) | O(n · c) | O(n · c) |

Hill and valley are invented, and so are all the people. In real life, it is about origin, gender or age, and in many countries, the law forbids treating people differently for that. Separate limits for groups can also be forbidden. Ask somebody who knows the law.

## The code

From [loans.py](loans.py):

```python
def people(n: int = 20_000, seed: int = 0) -> dict[str, np.ndarray]:
    """People from two parts of a town, hill and valley. Both pay back equally often. But the savings of the valley people are often
    at a small bank that sends no reports, so that on paper, they look poorer than they are."""
    rng = np.random.default_rng(seed)
    valley = rng.random(n) < 0.4
    careful = rng.normal(0, 1, n)                                          # what really counts, and what nobody can see directly
    savings = careful + rng.normal(0, 0.6, n) - 0.9 * valley
    income = careful + rng.normal(0, 1.0, n)
    street = np.where(valley, 1.0, -1.0) + rng.normal(0, 0.7, n)           # the postcode nearly gives away the group
    pays = rng.random(n) < 1 / (1 + np.exp(-(1.8 * careful + 0.4)))
    return {"valley": valley, "savings": savings, "income": income, "street": street, "pays": pays}
```

```python
def old_decisions(p: dict[str, np.ndarray], seed: int = 1) -> np.ndarray:
    """What the clerks decided in the past. They looked at the savings, and trusted the valley a little less."""
    luck = np.random.default_rng(seed).normal(0, 0.5, len(p["pays"]))
    return p["savings"] + 0.6 * p["income"] - 0.5 * p["valley"] + luck > -0.2
```

```python
class Clerk:
    """A small model that learns from old cases who gets a loan."""

    def __init__(self, columns: list[str]) -> None:
        self.columns = columns

    def _table(self, p: dict[str, np.ndarray]) -> np.ndarray:
        return np.column_stack([p[c].astype(float) for c in self.columns] + [np.ones(len(p["pays"]))])

    def learn(self, p: dict[str, np.ndarray], answer: np.ndarray, steps: int = 400, pace: float = 0.8) -> Clerk:
        x, self.w = self._table(p), np.zeros(len(self.columns) + 1)
        for _ in range(steps):
            self.w -= pace * x.T @ (1 / (1 + np.exp(-(x @ self.w))) - answer) / len(x)
        return self

    def points(self, p: dict[str, np.ndarray]) -> np.ndarray:
        return 1 / (1 + np.exp(-(self._table(p) @ self.w)))
```

```python
def learn(self, p: dict[str, np.ndarray], answer: np.ndarray, steps: int = 400, pace: float = 0.8) -> Clerk:
    x, self.w = self._table(p), np.zeros(len(self.columns) + 1)
    for _ in range(steps):
        self.w -= pace * x.T @ (1 / (1 + np.exp(-(x @ self.w))) - answer) / len(x)
    return self
```

```python
def audit(yes: np.ndarray, p: dict[str, np.ndarray]) -> dict[str, dict[str, float]]:
    """For each group: how many get a loan, how many of the good payers get one, and how many loans are paid back."""
    out = {}
    for name, g in (("hill", ~p["valley"]), ("valley", p["valley"])):
        out[name] = {"yes": float(yes[g].mean()), "good": float(yes[g & p["pays"]].mean()), "back": float(p["pays"][g & yes].mean())}
    return out
```

```python
def fair_limits(points: np.ndarray, p: dict[str, np.ndarray], good: float) -> np.ndarray:
    """A separate limit for each group, so that good payers have the same chance everywhere."""
    limit = np.zeros(len(points))
    for g in (~p["valley"], p["valley"]):
        limit[g] = np.quantile(points[g & p["pays"]], 1 - good)
    return points > limit
```

```python
def profit(yes: np.ndarray, p: dict[str, np.ndarray], wins: float = 1, loses: float = 2) -> float:
    """What the bank earns with a hundred people: a loan that is paid back brings one, and a lost one costs two."""
    return float((wins * (yes & p["pays"]) - loses * (yes & ~p["pays"])).mean() * 100)
```

| File | What is in it |
| --- | --- |
| [loans.py](loans.py) | A loan model that treats two groups differently, although nobody has told it to. |
| [demo.py](demo.py) | Follows two neighbours from the hill and the valley to the same bank. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_loans.py](test_loans.py) | Tests of the bank. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Simply deleting the column with the group | Other columns, such as the postcode, give it away |
| Only looking at how many are right in total | A large group can hide the fact that a small one is treated badly |
| Believing that a computer is neutral | It repeats what people have done before |

## When to use it, and when not

- **Yes:** Whenever a model decides on people: loans, jobs, flats, insurance
- **No:** Do not let a model decide on its own if a person's life depends on it. Somebody has to be able to object.

## Try it yourself

1. Of 100 good payers in the valley, 38 get a loan. How many are turned down although they would pay back?

   <details><summary>Answer</summary>

   62.

   </details>

2. Why does the model know the group, although the column is missing?

   <details><summary>Answer</summary>

   The street gives it away, because almost only valley people live there.

   </details>

3. Can everybody have the same chance, and the same share of loans that are paid back?

   <details><summary>Answer</summary>

   Often not both at once, if the groups differ. Then people have to decide what matters more.

   </details>

## Sources

- Hardt and others, *Equality of Opportunity in Supervised Learning*, 2016; Obermeyer and others, *Dissecting Racial Bias in an Algorithm Used to Manage the Health of Populations*, 2019.

## The same, written in another way

- 01-fairness-v2: with the usual library, not written yet

---

Trust and safety. [All projects](../../index.md)
