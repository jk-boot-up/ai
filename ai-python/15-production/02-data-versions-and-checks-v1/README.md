# Data Versions and Checks

**Overnight, a small bakery earns twenty-five times as much as before. Nobody has baked more bread. One till has begun to count in cents.**

![whoever is strange has to wait outside, with a reason](docs/images/a-guard-at-the-door.svg)

Programs crash loudly when something is wrong. Data break silently. A column is suddenly in cents, a value is missing, and everything goes on running, only with wrong results.

Here, you put a guard at the door, who learns from good days what is normal. And you give each state of the data a name, so that you can always go back to it.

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
| **data validation** | checking data before anybody uses them |
| **schema** | which columns there are, and what may stand in them |
| **quarantine** | bad rows wait outside until somebody has looked at them |
| **data versioning** | each state gets a name, and can be fetched again |
| **content hash** | a name that is worked out from the content itself |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to check n rows with c columns | O(n · c) | O(n · c) | O(n · c) |
| Time to compare two states | O(n) | O(n) | O(n) |
| Space for v states | O(n), if nothing changes | O(v · n) | O(v · n) |

## The code

From [door.py](door.py):

```python
def day(n: int, orders: int = 400) -> list[dict]:
    """The sales of a bakery on one day. From day five on, one till sends its prices in cents, and forgets the kind now and then."""
    rng, rows = np.random.default_rng(n), []
    for i in range(orders):
        kind = KINDS[rng.integers(3)]
        row = {"id": n * 1000 + i, "till": int(rng.integers(1, 5)), "kind": kind, "price": round(PRICE[kind] * float(rng.uniform(0.9, 1.1)), 2),
               "pieces": int(rng.integers(1, 6))}
        if n >= 5 and row["till"] == 3:
            row["price"] = round(row["price"] * 100, 2)
            if rng.random() < 0.2:
                row["kind"] = None
        rows.append(row)
    return rows
```

```python
def takings(rows: list[dict]) -> float:
    return sum(r["price"] * r["pieces"] for r in rows)
```

```python
class Rules:
    """Learned from good days: which columns there are, which values occur, and how large the numbers may be."""

    def __init__(self, good: list[dict], room: float = 0.1) -> None:
        self.columns, self.range, self.values = set(good[0]), {}, {}
        for c in self.columns - {"id"}:
            seen = [r[c] for r in good]
            if isinstance(seen[0], str):
                self.values[c] = set(seen)
            else:
                low, high = min(seen), max(seen)
                self.range[c] = (low - room * (high - low), high + room * (high - low))

    def faults(self, row: dict) -> list[str]:
        """What is wrong with this row? An empty list means: come in."""
        if set(row) != self.columns:
            return ["columns"]
        out = [f"{c} is missing" for c in sorted(self.columns) if row[c] is None]
        out += [f"{c} is unknown" for c, v in sorted(self.values.items()) if row[c] is not None and row[c] not in v]
        return out + [f"{c} is out of range" for c, (a, b) in sorted(self.range.items()) if row[c] is not None and not a <= row[c] <= b]
```

```python
def faults(self, row: dict) -> list[str]:
    """What is wrong with this row? An empty list means: come in."""
    if set(row) != self.columns:
        return ["columns"]
    out = [f"{c} is missing" for c in sorted(self.columns) if row[c] is None]
    out += [f"{c} is unknown" for c, v in sorted(self.values.items()) if row[c] is not None and row[c] not in v]
    return out + [f"{c} is out of range" for c, (a, b) in sorted(self.range.items()) if row[c] is not None and not a <= row[c] <= b]
```

```python
def at_the_door(rows: list[dict], rules: Rules, too_many: float = 0.05) -> dict:
    """Bad rows wait outside. If there are too many of them, nobody comes in, and a person has to have a look."""
    inside, outside, why, seen = [], [], {}, set()
    for r in rows:
        faults = rules.faults(r) + (["seen twice"] if r.get("id") in seen else [])
        seen.add(r.get("id"))
        (outside if faults else inside).append(r)
        for f in faults:
            why[f] = why.get(f, 0) + 1
    return {"inside": inside, "outside": outside, "why": why, "stop": len(outside) > too_many * len(rows)}
```

```python
class Archive:
    """Keeps every state of the data under a name that follows from its content. The same content is only kept once."""

    def __init__(self) -> None:
        self.box: dict[str, str] = {}
        self.history: list[tuple[str, str]] = []

    def keep(self, rows: list[dict], note: str) -> str:
        text = json.dumps(rows, sort_keys=True)
        name = hashlib.sha256(text.encode()).hexdigest()[:8]
        self.box[name] = text
        self.history.append((name, note))
        return name

    def fetch(self, name: str) -> list[dict]:
        return json.loads(self.box[name])
```

```python
def keep(self, rows: list[dict], note: str) -> str:
    text = json.dumps(rows, sort_keys=True)
    name = hashlib.sha256(text.encode()).hexdigest()[:8]
    self.box[name] = text
    self.history.append((name, note))
    return name
```

```python
def fetch(self, name: str) -> list[dict]:
    return json.loads(self.box[name])
```

```python
def compare(old: list[dict], new: list[dict]) -> dict[str, int]:
    """What is new, what has gone, and what is different?"""
    a, b = {r["id"]: r for r in old}, {r["id"]: r for r in new}
    return {"new": len(b.keys() - a.keys()), "gone": len(a.keys() - b.keys()), "changed": sum(a[i] != b[i] for i in a.keys() & b.keys())}
```

| File | What is in it |
| --- | --- |
| [door.py](door.py) | The day the data changed: a guard at the door, and a name for each state of the data. |
| [demo.py](demo.py) | Follows a bakery on the day when one till begins to count in cents. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_door.py](test_door.py) | Tests of the guard at the door. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Silently throwing away bad rows | If a whole till is missing, the total is wrong as well. Count them, and tell somebody. |
| Repairing the original | Keep what was delivered. Perhaps the repair was the mistake. |
| Making the rules too narrow | On a festival day, everything is different, and the guard turns away good rows |

## When to use it, and when not

- **Yes:** Wherever data come from somebody else, day after day
- **No:** For a file that you use only once, looking at it yourself is enough

## Try it yourself

1. A price lies between 0.50 and 4.00 on good days. How far does the rule reach with ten percent of room?

   <details><summary>Answer</summary>

   From 0.15 to 4.35.

   </details>

2. Why does the guard stop everything if there are too many bad rows?

   <details><summary>Answer</summary>

   Then it is no longer a slip, but something bigger. What is left would give a wrong picture.

   </details>

3. Two states have the same name. What does that tell you?

   <details><summary>Answer</summary>

   Their content is the same, down to the last sign.

   </details>

## Sources

- Breck and others, *Data Validation for Machine Learning*, 2019; Schelter and others, *Automating Large-Scale Data Quality Verification*, 2018.

## The same, written in another way

- 02-data-versions-and-checks-v2: with the usual library, not written yet

---

Running AI for real. [All projects](../../index.md)
