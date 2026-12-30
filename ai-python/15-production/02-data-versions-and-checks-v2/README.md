# Data Versions and Checks

**The bakery has taken in sixty-eight thousand euros in a single day. The contract knows better: a till is counting in cents.**

![a contract that everybody can read](docs/images/a-contract.svg)

Our guard by hand learned by itself what is normal. A library lets you write it down, like a contract: this column, these values, this range. Anybody can read it, and the program enforces it.

Here, you write such a contract for the sales of a bakery, with a rule about two columns at the same time. All breaches are collected in one report. And every state of the data goes into an archive in which nothing can be exchanged in secret.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **schema, or data contract** | what the data have to look like, written down |
| **validation** | comparing the data with the contract |
| **cross-field rule** | a rule about several columns at the same time |
| **lineage** | where the data come from, and what has been done to them |
| **content address** | a name that follows from the content |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to check n rows with r rules | O(n · r) | O(n · r) | O(n · r) |
| Time to fetch a state | O(n) | O(n) | O(n) |
| Space for s states | O(n), if nothing changes | O(s · n) | O(s · n) |

## The code

From [contract.py](contract.py):

```python
class Sales(pa.DataFrameModel):
    """The contract. Whoever sends us sales has to keep to it."""

    id: Series[int] = pa.Field(unique=True)
    till: Series[int] = pa.Field(isin=[1, 2, 3, 4])
    kind: Series[str] = pa.Field(isin=list(PRICE))
    price: Series[float] = pa.Field(gt=0, lt=10)
    pieces: Series[int] = pa.Field(ge=1, le=50)

    @pa.dataframe_check
    def price_fits_the_kind(cls, t: pd.DataFrame) -> pd.Series:
        """A rule about two columns at the same time: nobody pays the price of a cake for a roll."""
        usual = t["kind"].map(PRICE)
        return usual.isna() | t["price"].between(usual * 0.5, usual * 2)

    class Config:
        strict = True  # no column may be missing, and none may be added in secret
```

```python
def check(t: pd.DataFrame) -> pd.DataFrame:
    """Looks at everything, and collects all the breaches, and not only the first one. An empty table means that all is well."""
    try:
        Sales.validate(t, lazy=True)
    except pa.errors.SchemaErrors as e:
        return e.failure_cases
    return pd.DataFrame(columns=["column", "check", "index"])
```

```python
def in_words(breaches: pd.DataFrame) -> dict[str, int]:
    """How many rows break which rule?"""
    names = {
        "not_nullable": "is missing",
        "isin": "is not allowed",
        "less_than": "is too large",
        "greater_than": "is too small",
        "greater_than_or_equal_to": "is too small",
        "less_than_or_equal_to": "is too large",
        "field_uniqueness": "occurs twice",
        "price_fits_the_kind": "does not fit the kind",
    }
    out: dict[str, set] = {}
    for column, rule, row in breaches[["column", "check", "index"]].itertuples(index=False):
        rule = str(rule).split("(")[0]
        column = "price" if rule == "price_fits_the_kind" else column if column in Sales.to_schema().columns else "columns"
        out.setdefault(f"{column} {names.get(rule, 'are not the agreed ones')}", set()).add(row)
    return {k: len(v) for k, v in sorted(out.items())}
```

```python
def clauses() -> dict[str, str]:
    """The contract in ordinary words, read off the rules themselves."""
    out = {}
    for name, c in Sales.to_schema().columns.items():
        k = {x.name: x.statistics for x in c.checks}
        low = k.get("greater_than", {}).get("min_value", k.get("greater_than_or_equal_to", {}).get("min_value"))
        high = k.get("less_than", {}).get("max_value", k.get("less_than_or_equal_to", {}).get("max_value"))
        out[name] = (
            "each only once"
            if c.unique
            else f"one of {', '.join(map(str, k['isin']['allowed_values']))}"
            if "isin" in k
            else f"between {low} and {high}"
        )
    return out
```

```python
def mend(t: pd.DataFrame) -> pd.DataFrame:
    """Turns cents back into euros, and leaves out what cannot be saved."""
    t = t.copy()
    wrong = t["price"] > t["kind"].map(PRICE).fillna(1) * 10
    t.loc[wrong, "price"] = (t.loc[wrong, "price"] / 100).round(2)
    return t.dropna(subset=["kind"])
```

```python
class Archive:
    """Keeps every state in a compact file. The name follows from the content, so nothing can be exchanged in secret."""

    def __init__(self, folder: Path) -> None:
        self.folder, self.notes = folder, []

    @staticmethod
    def name(t: pd.DataFrame) -> str:
        return hashlib.sha256(pd.util.hash_pandas_object(t, index=False).to_numpy().tobytes()).hexdigest()[:8]

    def keep(self, t: pd.DataFrame, note: str) -> str:
        n = self.name(t)
        t.to_csv(self.folder / f"{n}.csv.gz", index=False)
        self.notes.append((n, note))
        return n

    def fetch(self, n: str) -> pd.DataFrame:
        t = pd.read_csv(self.folder / f"{n}.csv.gz")
        if self.name(t) != n:
            raise ValueError("somebody has changed this file")
        return t
```

```python
def keep(self, t: pd.DataFrame, note: str) -> str:
    n = self.name(t)
    t.to_csv(self.folder / f"{n}.csv.gz", index=False)
    self.notes.append((n, note))
    return n
```

```python
def fetch(self, n: str) -> pd.DataFrame:
    t = pd.read_csv(self.folder / f"{n}.csv.gz")
    if self.name(t) != n:
        raise ValueError("somebody has changed this file")
    return t
```

| File | What is in it |
| --- | --- |
| [contract.py](contract.py) | The day the data changed, with a finished library: the rules for the data can be read like a contract, and every state can be fetched back. |
| [demo.py](demo.py) | Follows the sales of a bakery to a guard with a written contract. |
| [test_contract.py](test_contract.py) | Tests of the contract. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Stopping at the first breach | Collect all of them. Then you see at once that they all come from one till. |
| Making the contract too narrow | If the bread becomes a little dearer, the guard should not stop the whole bakery |
| Silently repairing the data | Keep the state as it came as well, and write down what you have changed |

## When to use it, and when not

- **Yes:** Wherever data go from one team or program to another
- **No:** For a quick look at a small table that nobody will need again

## Try it yourself

1. A roll for 2.90 euros keeps to the range from 0 to 10. Why is it noticed all the same?

   <details><summary>Answer</summary>

   There is a rule for two columns: the price has to fit the kind.

   </details>

2. 400 rows came in, and 380 are left. What happened to the others?

   <details><summary>Answer</summary>

   The kind was missing. Nobody can know what was sold there.

   </details>

3. Why does the archive notice that a file has been exchanged?

   <details><summary>Answer</summary>

   The name follows from the content. If the content changes, the name no longer fits.

   </details>

## Sources

- Schelter and others, *Automating Large-Scale Data Quality Verification*, 2018; the documentation of Pandera.

## The same, written in another way

- [02-data-versions-and-checks-v1](../02-data-versions-and-checks-v1): by hand

---

Running AI for real. [All projects](../../index.md)
