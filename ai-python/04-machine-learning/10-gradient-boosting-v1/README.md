# Gradient Boosting

**How many bicycles will be needed tomorrow? Each helper only corrects what the ones before got wrong.**

![many small steps](docs/images/do-not-believe-her-completely.svg)

In a forest, all trees work at the same time and vote. In boosting they stand in a line. The first one guesses, the next one looks only at the mistakes that are left, and so on.

Each helper is tiny: one question, two numbers. Hundreds of them together make one of the strongest models for tables that exist. In competitions with tables, boosting has won more often than anything else.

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
| **residual** | what is still wrong: the truth minus the answer so far |
| **weak learner** | a very small model that is only a little better than guessing |
| **stump** | a tree with one single question |
| **learning rate** | which part of each correction is really used |
| **early stopping** | no more helpers once new examples get worse |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, h helpers, n rows, k columns | O(h · k · n) with sorted columns | O(h · k · n log n) | O(h · k · n log n), and one after another |
| Time for one answer | O(h) | O(h) | O(h) |
| Space | O(h) | O(h) | O(n + h) |
| Quality | good settings: hard to beat | very good | thousands of helpers on 40 days: they learn accidents |

For plain amounts, "what is still wrong" is exactly the slope of the loss, turned round. So each helper is one step downhill, and that is where the word gradient comes from.

## The code

From [boost.py](boost.py):

```python
def best_stump(X: np.ndarray, wrong: np.ndarray) -> Stump:
    """The question and the two numbers that take away most of what is still wrong. O(columns * n log n)."""
    best, answer = -np.inf, Stump(0, np.inf, float(wrong.mean()), 0.0)
    n, total = len(wrong), wrong.sum()
    for column in range(X.shape[1]):
        order = np.argsort(X[:, column], kind="stable")
        v, left = X[order, column], np.cumsum(wrong[order])[:-1]
        k = np.arange(1, n)
        gain = left**2 / k + (total - left) ** 2 / (n - k)
        gain[v[1:] == v[:-1]] = -np.inf
        i = int(np.argmax(gain))
        if gain[i] > best:
            best = gain[i]
            answer = Stump(column, float((v[i] + v[i + 1]) / 2), float(left[i] / (i + 1)), float((total - left[i]) / (n - i - 1)))
    return answer
```

```python
@dataclass
class Boosting:
    """The answer is the average, plus a small part of what each helper says."""

    helpers: int = 100
    rate: float = 0.1
    start: float = 0.0
    team: list[Stump] = field(default_factory=list)

    def fit(self, X: np.ndarray, y: np.ndarray) -> Boosting:
        """Every helper looks only at the mistakes that are left. One must wait for the other, so this cannot be done at the same time."""
        self.start, self.team = float(y.mean()), []
        answer = np.full(len(y), self.start)
        for _ in range(self.helpers):
            helper = best_stump(X, y - answer)
            answer += self.rate * helper(X)
            self.team.append(helper)
        return self

    def predict(self, X: np.ndarray, helpers: int | None = None) -> np.ndarray:
        return self.start + self.rate * sum((h(X) for h in self.team[:helpers]), np.zeros(len(X)))
```

| File | What is in it |
| --- | --- |
| [boost.py](boost.py) | Each helper corrects the one before: small trees that learn what is still wrong. |
| [demo.py](demo.py) | Follows a bicycle rental that wants to know how many bicycles it will need tomorrow. |
| [test_boost.py](test_boost.py) | Tests of the smallest tree and of the team. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| As many helpers as possible | Watch new examples, and stop when they get worse |
| A learning rate of 1 | Smaller steps with more helpers are usually safer |
| Growing the helpers at the same time | Each one needs the mistakes of the one before. Only the work inside one helper can be split up. |

## When to use it, and when not

- **Yes:** Tables, when the last bit of quality counts
- **No:** When there is no time to try settings: a forest is more forgiving
- **No:** Pictures, sound and texts

## Try it yourself

1. The average is 63. The first helper says +25 for a warm day. The rate is 0.1. What is the answer now?

   <details><summary>Answer</summary>

   63 + 2.5 = 65.5, so about 66.

   </details>

2. Why can a team of stumps not learn that rain matters only when it is warm?

   <details><summary>Answer</summary>

   Each stump looks at one column, and the results are only added. Trees with two or more questions can do it.

   </details>

3. What is different from a forest?

   <details><summary>Answer</summary>

   A forest works side by side and votes. Here each one works on the mistakes of the ones before, and all are added up.

   </details>

## Sources

- Friedman, *Greedy Function Approximation: A Gradient Boosting Machine*, 2001.
- The bicycles are made up.

## The same, written in another way

- [10-gradient-boosting-v2](../10-gradient-boosting-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
