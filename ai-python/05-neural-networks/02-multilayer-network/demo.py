"""Follows a light with two switches, which one neuron cannot understand, and three neurons can."""

import numpy as np
from network import imitate, one_but_not_both, random_network, relu, same

SWITCHES = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])


def water(t: np.ndarray) -> np.ndarray:
    """The height of a tide over one day, between 0 and 1."""
    return 0.5 + 0.3 * np.sin(2 * np.pi * 2 * t) + 0.12 * np.sin(2 * np.pi * t)


def main() -> None:
    net = one_but_not_both()
    print("A light with two switches")
    for x in SWITCHES:
        print(f"  {'down' if not x[0] else 'up':<5}{'down' if not x[1] else 'up':<5} light {'on' if x[0] != x[1] else 'off'}")

    print("\nThree neurons")
    for x in SWITCHES:
        hidden = net.layers[0](x)
        print(f"  {x.astype(int).tolist()}: at least one {hidden[0]:.0f}, both {hidden[1]:.0f}: light {'on' if net(x)[0] else 'off'}")
    print(f"  {net.size} numbers in all")

    print("\nA new view")
    seen = {tuple(net.layers[0](x).astype(int).tolist()) for x in SWITCHES}
    print(f"  four positions of the switches become {len(seen)} points: {', '.join(map(str, sorted(seen)))}")

    print("\nWithout a bend")
    flat, bent = random_network([1, 50, 50, 1], same), random_network([1, 50, 50, 1], relu)
    x = np.array([[0.0], [1.0], [2.0]])
    for name, n in (("without", flat), ("with", bent)):
        y = n(x).ravel()
        steps = np.diff(y)
        print(f"  {name:<8} a bend: from 0 to 1 it changes by {steps[0]:.1f}, from 1 to 2 by {steps[1]:.1f}")

    print("\nImitate any curve")
    t = np.linspace(0, 0.9999, 2000)
    for steps in (4, 16, 64):
        n = imitate(water, steps)
        print(f"  {2 * steps:>3} neurons: wrong by {np.abs(n(t[:, None]).ravel() - water(t)).mean():.3f} on average")

    print("\nA thousand at once")
    big = random_network([64, 128, 10], relu)
    out = big(np.zeros((1000, 64)))
    print(f"  1,000 pictures with 64 points go through {big.size:,} numbers in two multiplications; the answer has the shape {out.shape}")


if __name__ == "__main__":
    main()
