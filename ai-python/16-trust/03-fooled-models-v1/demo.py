"""Follows a digit that hardly changes, and becomes something else."""

import numpy as np
from panda import Net, digits, fool, noise


def main() -> None:
    x, y, tx, ty = digits()
    net = Net().learn(x, y)
    print("A good model")
    print(f"  learned from {len(x):,} digits, {net.right(tx, ty):.0%} of {len(tx)} new ones are right")

    much = 0.1
    bad = fool(net, tx, ty, much)
    p, q = net.sure(tx), net.sure(bad)
    i = int(np.argmax(np.where((p.argmax(1) == ty) & (q.argmax(1) != ty), q.max(1) * p.max(1), 0)))
    print("\nA digit becomes another one")
    print(f"  before: it is a {p[i].argmax()}, {p[i].max():.0%} sure, and that is right")
    print(f"  each dot is changed by at most {much:.0%}")
    print(f"  after:  it is a {q[i].argmax()}, {q[i].max():.0%} sure")

    print("\nNot just any change")
    print("  change   by chance   on purpose")
    for m in (0.05, 0.1, 0.2):
        print(f"  {m:>6.0%}   {net.right(noise(tx, m), ty):>9.0%}   {net.right(fool(net, tx, ty, m), ty):>10.0%}")

    other = Net(80, seed=7).learn(x, y, seed=7)
    print("\nIt works on strangers, too")
    print(f"  another model, trained separately: {other.right(tx, ty):.0%} right")
    print(f"  with the pictures made for the first one: {other.right(bad, ty):.0%} right")

    hard = Net().learn(x, y, tricks=much)
    print("\nPractise with the tricks")
    print(f"  {'':<22}normal   fooled")
    print(f"  {'as before':<22}{net.right(tx, ty):>6.0%}   {net.right(bad, ty):>6.0%}")
    print(f"  {'practised with tricks':<22}{hard.right(tx, ty):>6.0%}   {hard.right(fool(hard, tx, ty, much), ty):>6.0%}")
    print(f"  and with twice as much change: {hard.right(fool(hard, tx, ty, 2 * much), ty):.0%}")


if __name__ == "__main__":
    main()
