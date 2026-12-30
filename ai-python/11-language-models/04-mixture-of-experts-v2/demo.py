"""Follows letters that are to be translated with one of thirty-two secret codes, and the experts for it."""

import torch
from experts import Model, learn, notes, right, used


def main() -> None:
    torch.set_num_threads(2)
    x, y = notes(1)
    print("Many secret codes")
    print(f"  code {x[0, 0] - 20}: letters {' '.join(str(v) for v in x[0, 1:8].tolist())} -> {' '.join(str(v) for v in y[0, 1:8].tolist())}")

    print("\nOne thinker or many")
    keep = None
    for name, kw in (("one small", {"experts": 1, "asked": 1}), ("one large", {"experts": 1, "asked": 1, "inner": 48}), ("eight small, two asked", {})):
        m = Model(**kw)
        learn(m)
        all_, work = used(m)
        print(f"  {name:<23} {all_:>6,} weights, {work:>6,} of them work for a letter: {right(m):>4.0%} right")
        keep = m

    print("\nWho is asked")
    with torch.no_grad():
        x, _ = notes(1000, seed=3)
        keep(x)
    print("  share of the work: " + ", ".join(f"{'ABCDEFGH'[i]} {v:.0%}" for i, v in enumerate(keep.think.busy.tolist())))
    who = keep.think.who[:, 1:]
    for code in range(3):
        n = torch.bincount(who[x[:, 0] == 20 + code].flatten(), minlength=8)
        best = n.topk(3)
        print(f"  code {code}: mostly " + ", ".join(f"{'ABCDEFGH'[i]} {v / n.sum():.0%}" for v, i in zip(best.values.tolist(), best.indices.tolist(), strict=True)))

    print("\nWithout a fair doorman")
    m = Model()
    learn(m, fair=0.0)
    with torch.no_grad():
        m(x)
    print(f"  the busiest expert does {m.think.busy.max():.0%} of the work, the laziest {m.think.busy.min():.0%}; {right(m):.0%} right")
    m = Model()
    learn(m)
    with torch.no_grad():
        m(x)
    print(f"  with a fair one: {m.think.busy.max():.0%} and {m.think.busy.min():.0%}; {right(m):.0%} right")

    print("\nIn a large model")
    print("  a well-known open one has 671 billion weights, and 37 billion of them work for each word: " f"{37 / 671:.1%}")


if __name__ == "__main__":
    main()
