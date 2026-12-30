# Explaining a Decision

**One new column, and suddenly the model is twice as good. Everybody is delighted, until somebody asks why.**

![the answer was hidden in the question](docs/images/too-good-to-be-true.svg)

By hand, we shared out an answer fairly among four columns, by trying out every order. With fifteen columns, there are more than a million million orders. A library knows a short cut for models made of trees, and still gets the exact result.

You ask why a flat costs what it costs, and see that the same floor is good in one house and bad in another. And you find a column that gives away the answer, which no exam would have shown you.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 7 seconds and about 220 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **SHAP value** | the fair share of a column in one answer |
| **base value** | what the model says if it knows nothing at all |
| **interaction** | what one column does depends on another one |
| **leakage** | a column that already contains the answer |
| **global importance** | how much a column moves the answers on average |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the shares, by hand, with k columns | O(2^k) | O(k!) | O(k!) |
| Time with trees, t trees with depth d | O(t · 2^d · d) | O(t · 2^d · d²) | O(t · 2^d · d²) |
| Space for n answers | O(n · k) | O(n · k) | O(n · k) |

## The code

From [lens.py](lens.py):

```python
class Lens:
    """A model of many small trees, and the library that looks into it. For trees, there is a short cut through all the orders."""

    def __init__(self, t: pd.DataFrame, rent: np.ndarray) -> None:
        self.columns = list(t.columns)
        self.model = GradientBoostingRegressor(n_estimators=150, max_depth=3, learning_rate=0.1, random_state=0).fit(t, rent)
        self.inside = shap.TreeExplainer(self.model)
        self.base = float(np.ravel(self.inside.expected_value)[0])  # what the model says if it knows nothing at all

    def shares(self, t: pd.DataFrame) -> pd.DataFrame:
        """For each flat and each column: how many euros does it add or take away?"""
        return pd.DataFrame(self.inside.shap_values(t), columns=self.columns, index=t.index)

    def why(self, t: pd.DataFrame, i: int, n: int = 4) -> list[tuple[str, float]]:
        """The most important reasons for one flat."""
        s = self.shares(t.loc[[i]]).iloc[0]
        return [(c, float(s[c])) for c in s.abs().sort_values(ascending=False).index[:n]]

    def for_everybody(self, t: pd.DataFrame) -> pd.Series:
        return self.shares(t).abs().mean().sort_values(ascending=False)

    def off(self, t: pd.DataFrame, rent: np.ndarray) -> float:
        return float(np.abs(self.model.predict(t) - rent).mean())
```

```python
def shares(self, t: pd.DataFrame) -> pd.DataFrame:
    """For each flat and each column: how many euros does it add or take away?"""
    return pd.DataFrame(self.inside.shap_values(t), columns=self.columns, index=t.index)
```

```python
def why(self, t: pd.DataFrame, i: int, n: int = 4) -> list[tuple[str, float]]:
    """The most important reasons for one flat."""
    s = self.shares(t.loc[[i]]).iloc[0]
    return [(c, float(s[c])) for c in s.abs().sort_values(ascending=False).index[:n]]
```

```python
def for_everybody(self, t: pd.DataFrame) -> pd.Series:
    return self.shares(t).abs().mean().sort_values(ascending=False)
```

```python
def by_floor(lens: Lens, t: pd.DataFrame, lift: bool) -> tuple[float, float]:
    """The share of the floor, at the bottom and at the top, for houses with or without a lift."""
    s = lens.shares(t)["floor"] + lens.shares(t)["lift"]
    g = t["lift"] == lift
    return float(s[g & (t["floor"] <= 1)].mean()), float(s[g & (t["floor"] >= 7)].mean())
```

```python
def flats(n: int = 1500, seed: int = 0, leak: bool = False) -> tuple[pd.DataFrame, np.ndarray]:
    """Flats in a town, and their rent. With `leak`, somebody has put a column into the table that is only known when the rent is."""
    rng = np.random.default_rng(seed)
    size, km, floor, year = rng.uniform(25, 130, n), rng.gamma(2, 2, n), rng.integers(0, 9, n), rng.integers(1900, 2025, n)
    lift, garden, noisy = rng.random(n) < 0.4, rng.random(n) < 0.2, rng.random(n) < 0.3
    rent = 200 + 9 * size - 35 * km - 80 * noisy + 90 * garden + np.where(lift, 12 * floor, -25 * floor) + 0.8 * (year - 1900) + rng.normal(0, 40, n)
    t = pd.DataFrame({"size": size, "km to the centre": km, "floor": floor, "year": year, "lift": lift, "garden": garden, "noisy": noisy}).astype(
        float
    )
    for c in NOISE:
        t[c] = rng.normal(0, 1, n)  # eight columns without any meaning
    if leak:
        t["insurance"] = rent * 0.1 + rng.normal(0, 3, n)  # it is worked out from the rent
    return t, rent
```

| File | What is in it |
| --- | --- |
| [lens.py](lens.py) | Why does the model say that? A library shares out the answer among many columns, and in doing so, finds a column that should not be there. |
| [demo.py](demo.py) | Follows the rent of a flat through fifteen columns, and finds one column too many. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_lens.py](test_lens.py) | Tests of the lens. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Being pleased about a model that is suddenly much better | First ask what it is looking at. Often, a column gives away the answer. |
| Reading the shares as causes | They say what the model does, and not how the world works. Nobody lowers a rent by painting over the year in which the house was built. |
| Only looking at the average | The floor hardly counts on average, and still decides for a flat at the top without a lift |

## When to use it, and when not

- **Yes:** Before a model is used, and whenever somebody asks why
- **No:** If a simple model is just as good. Then you can read the reasons straight off it.

## Try it yourself

1. The average flat costs 770 euros, and the shares add up to minus 97. What does the model say?

   <details><summary>Answer</summary>

   About 673 euros. The shares always add up exactly.

   </details>

2. Why does a high floor sometimes add something, and sometimes take something away?

   <details><summary>Answer</summary>

   With a lift, people like the view. Without one, they have to climb the stairs.

   </details>

3. The insurance is one tenth of the rent. Why must it not be in the table?

   <details><summary>Answer</summary>

   It is only known when the rent is known. For a new flat, you do not have it yet.

   </details>

## Sources

- Lundberg and Lee, *A Unified Approach to Interpreting Model Predictions*, 2017; Lundberg and others, *From Local Explanations to Global Understanding with Explainable AI for Trees*, 2020.

## The same, written in another way

- [02-explaining-a-decision-v1](../02-explaining-a-decision-v1): by hand

---

Trust and safety. [All projects](../../index.md)
