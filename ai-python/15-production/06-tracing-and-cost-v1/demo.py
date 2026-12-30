"""Follows one question through a help desk, and writes a receipt for it."""

import numpy as np
from receipt import Trace, answer, lines, many


def main() -> None:
    t = Trace()
    one = answer(t, np.random.default_rng(3))
    print("One question")
    print(f"  the visitor sees one answer, after {one.took:.1f} seconds")
    print(f"  behind it there were {len(one.all()) - 1} steps")

    print("\nThe receipt")
    for line in lines(one):
        print(f"  {line}")

    day, _ = many(1000)
    cost = np.array([s.cost for s in day])
    print("\nA whole day")
    print(f"  1,000 questions cost {cost.sum() / 100:.2f} euros, half of them less than {np.median(cost):.1f} cents each")
    print(f"  the most expensive one cost {cost.max():.0f} cents")

    print("\nWhere does the money go")
    top = np.sort(cost)[::-1]
    print(f"  the 50 most expensive questions make up {top[:50].sum() / cost.sum():.0%} of the bill")
    worst = day[int(cost.argmax())]
    print(f"  the worst one was written {sum(s.name.startswith('write') for s in worst.all())} times")
    parts = {k: sum(s.own for q in day for s in q.all() if s.name.startswith(k)) for k in ("write", "check")}
    print(f"  writing: {parts['write'] / cost.sum():.0%}, checking: {parts['check'] / cost.sum():.0%}")
    read = sum(s.read for q in day for s in q.all()) / 1e6
    wrote = sum(s.wrote for q in day for s in q.all()) / 1e6
    print(f"  {read:.1f} million words were read, and {wrote:.1f} million written")

    print("\nA purse for each question")
    print("  at most   the day   broken off")
    for purse in (None, 20, 10):
        d, stopped = many(1000, purse)
        name = f"{purse} cents" if purse else "no limit"
        print(f"  {name:<8}  {sum(s.cost for s in d) / 100:>5.2f} €   {stopped:>10}")


if __name__ == "__main__":
    main()
