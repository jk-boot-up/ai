# Explaining a Decision

**Nineteen out of a hundred, says the model. So, no loan. But why? A number is not an answer that anybody can accept.**

![every order, and then the average](docs/images/share-it-out-fairly.svg)

Many models only give a number, and do not say how it came about. Whoever is turned down wants to know the reason, and in many countries, they have a right to it.

Here, you ask a model from outside, without looking into it, in three ways: hide something, share it out fairly, and look for what would have to be different.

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
| **black box** | a model that can only be asked, but not looked into |
| **attribution** | how much each piece of information contributed |
| **Shapley value** | a fair share, averaged over every possible order |
| **counterfactual** | what would have to be different for a different answer |
| **global explanation** | what counts on average, for everybody |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for c columns, hiding one at a time | O(c) questions | O(c) | O(c) |
| Time for fair shares | O(2ᶜ) questions | O(2ᶜ) | O(2ᶜ), and c! orders to average |
| Space | O(2ᶜ) | O(2ᶜ) | O(2ᶜ) |

The model of the bank is made up, and has a hidden rule: debts are much worse for people who have just begun a job. The explanations have to find that out by asking.

## The code

From [reasons.py](reasons.py):

```python
def people(n: int = 300, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    return np.column_stack([rng.normal(2800, 700, n).clip(1000), rng.gamma(2, 3000, n), rng.gamma(1.5, 4000, n), rng.integers(0, 20, n)]).round()
```

```python
def points(x: np.ndarray) -> np.ndarray:
    """The model of the bank. From outside, only its answer can be seen: from 0 to 100, and from 50 on, there is a loan.
    Debts are much worse if somebody has only just begun a job."""
    income, savings, debts, years = np.atleast_2d(x).T
    new = years < 2
    raw = (income - 2800) / 700 + np.minimum(savings, 10_000) / 5000 - debts / 5000 * (1 + 1.2 * new) - 0.3 * new
    return 100 / (1 + np.exp(-raw))
```

```python
def without(person: np.ndarray, others: np.ndarray, known: tuple[int, ...]) -> float:
    """What would the model say if it only knew some of the columns? The others are taken from other people, and then averaged."""
    x = others.copy()
    x[:, list(known)] = person[list(known)]
    return float(points(x).mean())
```

```python
def one_at_a_time(person: np.ndarray, others: np.ndarray) -> dict[str, float]:
    """Hides one column at a time. Easy, but what works together is counted twice, or not at all."""
    everything = tuple(range(len(COLUMNS)))
    full = float(points(person)[0])
    return {c: full - without(person, others, tuple(k for k in everything if k != i)) for i, c in enumerate(COLUMNS)}
```

```python
def fair_shares(person: np.ndarray, others: np.ndarray) -> dict[str, float]:
    """Lets the columns come into the room in every possible order. Each one gets the average of what it changed on its arrival."""
    n = len(COLUMNS)
    value = {k: without(person, others, k) for r in range(n + 1) for k in combinations(range(n), r)}
    share = np.zeros(n)
    for order in permutations(range(n)):
        for i, c in enumerate(order):
            share[c] += value[tuple(sorted(order[: i + 1]))] - value[tuple(sorted(order[:i]))]
    return dict(zip(COLUMNS, (share / factorial(n)).tolist(), strict=True))
```

```python
def what_would_help(person: np.ndarray, column: str, up: bool, most: int = 200) -> float | None:
    """The smallest change of one column with which the answer becomes a yes."""
    i, x = COLUMNS.index(column), person.astype(float).copy()
    for _ in range(most):
        x[i] = max(0, x[i] + (1 if up else -1) * STEP[column])
        if points(x)[0] >= LIMIT:
            return float(x[i])
        if x[i] == 0 and not up:
            return None
    return None
```

```python
def for_everybody(group: np.ndarray, others: np.ndarray) -> dict[str, float]:
    """How much does each column move the answer, on average over many people, no matter in which direction?"""
    all_ = [fair_shares(p, others) for p in group]
    return {c: float(np.mean([abs(a[c]) for a in all_])) for c in COLUMNS}
```

| File | What is in it |
| --- | --- |
| [reasons.py](reasons.py) | Why was I turned down? Three ways of asking a model that only says a number. |
| [demo.py](demo.py) | Follows somebody who was turned down, and wants to know why. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_reasons.py](test_reasons.py) | Tests of the reasons. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing that the explanation describes the world | It only describes the model. If that is wrong, so is the reason. |
| Giving advice that nobody can follow | Become ten years younger is no help. Only name what a person can change. |
| Forgetting with whom somebody is compared | All shares refer to the average of a group. With another group, they are different. |

## When to use it, and when not

- **Yes:** When a decision concerns a person, and for finding mistakes in your own model
- **No:** If a simple model is just as good: a short list of rules needs no explanation

## Try it yourself

1. The average is 45, and the model says 19. What do all the fair shares add up to?

   <details><summary>Answer</summary>

   Minus 26, or more exactly minus 25.2, because both numbers were rounded.

   </details>

2. There are 4 columns. In how many orders can they come into the room?

   <details><summary>Answer</summary>

   24.

   </details>

3. Why do the debts help Ben a little, although debts are bad?

   <details><summary>Answer</summary>

   He has fewer than most of the people with whom he is compared.

   </details>

## Sources

- Lundberg and Lee, *A Unified Approach to Interpreting Model Predictions*, 2017; Wachter and others, *Counterfactual Explanations Without Opening the Black Box*, 2017.

## The same, written in another way

- 02-explaining-a-decision-v2: with the usual library, not written yet

---

Trust and safety. [All projects](../../index.md)
