"""Follows a finished network that is to learn something new, without being rebuilt."""

import copy

import numpy as np
from addon import Net, changed_teacher, error, learn, rows


def main() -> None:
    old, x = Net(seed=5), rows(3000, 1)
    base = Net(seed=6)
    learn(base, x, old.forward(x), 40, 0.005)
    new = changed_teacher(old, 2)
    few = rows(150, 2)
    y = new.forward(few)
    print("A finished network")
    print(f"  {sum(W.size for W in base.W):,} weights; error in the old task {error(base, old):.3f}, in the new one {error(base, new):.3f}")

    print("\nTwo narrow tables")
    net = copy.deepcopy(base)
    net.attach(2)
    A, B = net.addon[0]
    print(f"  a table of {base.W[0].shape[0]} by {base.W[0].shape[1]} has {base.W[0].size:,} numbers; {A.shape[0]} by {A.shape[1]} and {B.shape[0]} by {B.shape[1]} have {A.size + B.size}")
    print(f"  at first, nothing has changed: {np.allclose(net.forward(few), base.forward(few))}")

    print("\nLearn with 150 examples")
    whole = copy.deepcopy(base)
    learn(whole, few, y)
    learn(net, few, y)
    fresh = Net(seed=7)
    learn(fresh, few, y)
    for name, n, size in (("a new network from nothing", fresh, 3000), ("change all weights", whole, 3000), ("only the add-on", net, sum(a.size + b.size for a, b in net.addon))):
        print(f"  {name:<27} {size:>5,} weights learn, error {error(n, new):.3f}")

    print("\nHow narrow")
    for rank in (1, 2, 4, 16):
        n = copy.deepcopy(base)
        n.attach(rank)
        learn(n, few, y)
        print(f"  {rank:>2} wide: {sum(a.size + b.size for a, b in n.addon):>5,} weights, error {error(n, new):.3f}")

    print("\nTake it off, or melt it in")
    addon, net.addon = net.addon, None
    print(f"  taken off: error in the old task {error(net, old):.3f}, as before")
    net.addon = addon
    before = net.forward(few)
    net.melt()
    print(f"  melted in: the same answers {np.allclose(net.forward(few), before)}, and no extra table any more")


if __name__ == "__main__":
    main()
