"""Follows the sales of a bakery to a guard with a written contract."""

import tempfile
from pathlib import Path

from contract import Archive, check, clauses, day, in_words, mend, takings


def main() -> None:
    print("A contract")
    for name, rule in clauses().items():
        print(f"  {name:<6} {rule}")
    print("  and one rule for two columns: the price has to fit the kind")

    print("\nFour quiet days")
    for n in range(1, 5):
        print(f"  day {n}: {len(check(day(n)))} bad rows, {takings(day(n)):,.0f} euros")

    t = day(5)
    b = check(t)
    print("\nThe day the data changed")
    print(f"  {takings(t):,.0f} euros, and {b['index'].nunique()} of {len(t)} rows break the contract")
    for rule, k in in_words(b).items():
        print(f"    {rule}: {k} rows")
    rows = t.loc[b["index"].dropna().astype(int).unique()]
    print(f"  all of them come from till {', '.join(map(str, sorted(rows['till'].unique())))}")

    odd = day(1)
    odd.loc[odd.index[odd["kind"] == "roll"][0], "price"] = 2.9
    print("\nA rule for two columns")
    print(f"  a roll for 2.90 euros: {', '.join(in_words(check(odd)))}")
    print(f"  a new column that nobody has announced: {', '.join(in_words(check(day(1).assign(discount=0.1))))}")

    with tempfile.TemporaryDirectory() as folder:
        a = Archive(Path(folder))
        raw, good = a.keep(t, "as it came"), a.keep(mend(t), "cents turned into euros")
        print("\nKeep every state")
        for n, note in a.notes:
            print(f"  {n}: {note}, {len(a.fetch(n))} rows, {takings(a.fetch(n)):,.0f} euros, {check(a.fetch(n))['index'].nunique()} bad rows")
        a.fetch(raw).assign(price=1.0).to_csv(a.folder / f"{good}.csv.gz", index=False)
        try:
            a.fetch(good)
        except ValueError as e:
            print(f"  exchanged in secret: {e}")


if __name__ == "__main__":
    main()
