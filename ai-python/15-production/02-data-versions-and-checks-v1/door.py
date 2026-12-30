"""The day the data changed: a guard at the door, and a name for each state of the data."""

import hashlib
import json

import numpy as np

KINDS = ["bread", "cake", "roll"]
PRICE = {"bread": 3.5, "cake": 2.8, "roll": 0.6}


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


def takings(rows: list[dict]) -> float:
    return sum(r["price"] * r["pieces"] for r in rows)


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


def compare(old: list[dict], new: list[dict]) -> dict[str, int]:
    """What is new, what has gone, and what is different?"""
    a, b = {r["id"]: r for r in old}, {r["id"]: r for r in new}
    return {"new": len(b.keys() - a.keys()), "gone": len(a.keys() - b.keys()), "changed": sum(a[i] != b[i] for i in a.keys() & b.keys())}
