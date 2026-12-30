"""Follows a shoe shop through four weeks, and in three of them, something is different."""

import tempfile
from pathlib import Path

from guard import alarms, compare, detective, orders, report

WEEKS = {"quiet": "a quiet week", "younger": "younger customers", "fashion": "red is in fashion", "hidden": "old and dear no longer go together"}


def main() -> None:
    before = orders(3000, 0)
    weeks = {name: orders(1000, i + 1, what) for i, (what, name) in enumerate(WEEKS.items())}
    print("Finished tests")
    for name in ("a quiet week", "younger customers", "red is in fashion"):
        t = compare(before, weeks[name])
        print(f"  {name}: {', '.join(f'{r.column} {r.distance:.2f}' for r in t.itertuples())}; alarm: {', '.join(alarms(t)) or 'none'}")

    print("\nTiny, but no accident")
    a, b = orders(60000, 8), orders(60000, 9)
    b["age"] += 0.4
    t = compare(a, b).iloc[0]
    print(f"  60,000 orders, and people are five months older: distance {t['distance']:.3f}, by chance in {t['p']:.4%} of all cases")
    print(f"  alarm: {', '.join(alarms(compare(a, b))) or 'none, because it is too small to matter'}")

    name = WEEKS["hidden"]
    print("\nWhat no column shows")
    t = compare(before, weeks[name])
    print(f"  {name}: {', '.join(f'{r.column} {r.distance:.2f}' for r in t.itertuples())}; alarm: {', '.join(alarms(t)) or 'none'}")
    for n, w in (("before", before), ("now", weeks[name])):
        print(f"  age and price go together, {n}: {w['age'].corr(w['price']):.2f}")

    print("\nA detective")
    for n, w in weeks.items():
        print(f"  {n}: tells old from new in {detective(before.sample(1000, random_state=1), w):.0%}")

    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "report.html"
        t = report(before.sample(1000, random_state=1), weeks, file)
        print("\nA report for everybody")
        for r in t.itertuples():
            print(f"  {r.week}: {r.verdict}")
        print(f"  a page for the browser, with a table of {file.read_text().count('<tr') - 1} weeks")


if __name__ == "__main__":
    main()
