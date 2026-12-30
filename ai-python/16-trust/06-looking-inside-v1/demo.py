"""Opens a network, and asks a single unit what it is there for."""

import numpy as np
from inside import Net, digits, draw, hidden_share, loudest, probe, push, specialist


def main() -> None:
    x, y, tx, ty = digits()
    net = Net().learn(x, y)
    print("A closed box")
    print(f"  {net.a.size + net.b.size + 34:,} numbers, and {net.right(tx, ty):.0%} of the new digits are right")

    unit, digit, share = specialist(net, x, y)
    print("\nWhen does it call")
    print(f"  of the 50 pictures for which one unit calls the loudest, {share:.0%} show a {digit}")
    mixed = min(range(24), key=lambda u: np.bincount(y[loudest(net, x, u)], minlength=10).max())
    count = np.bincount(y[loudest(net, x, mixed)], minlength=10)
    print(f"  another one calls for {(count > 4).sum()} different digits")

    print("\nWhat does it look at")
    for row in draw(net.a[:, unit]):
        print(f"  {row}")

    lost = hidden_share(net, tx, ty, unit)
    print("\nSwitch it off")
    print(f"  all digits: {net.right(tx, ty):.0%} right before, {net.right(tx, ty, [unit]):.0%} after")
    worst = max(lost, key=lost.get)
    print(f"  the {worst} loses the most: {lost[worst]:.0%} of them are no longer recognised")

    fresh = Net(seed=3)
    print("\nWhat it knows without being asked")
    even, new = y % 2 == 0, ty % 2 == 0
    print(f"  even or odd can be read off the units: {probe(net.units(x), even, net.units(tx), new):.0%} right")
    print(f"  off a network that has learned nothing: {probe(fresh.units(x), even, fresh.units(tx), new):.0%} right")
    print("  nobody had ever told it anything about even and odd")

    print("\nTurn the knob")
    ones = tx[ty == 1]
    for much in (0, 2, 4, 8):
        got = push(net, ones, 7, 1, much)
        print(f"  pushed by {much}: {(got == 1).mean():>4.0%} are a 1, {(got == 7).mean():>4.0%} are a 7")


if __name__ == "__main__":
    main()
