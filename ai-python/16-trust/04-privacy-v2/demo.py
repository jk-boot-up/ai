"""Follows a spy who asks a network who has been in its school."""

from school import learn, learn_privately, people, right, spy


def main() -> None:
    x, y, ox, oy, tx, ty = people()
    net = learn(x, y)
    print("Learned by heart")
    print(f"  {len(x)} people, and about every tenth of them has told us something strange")
    print(f"  the network repeats {right(net, x, y):.0%} of what they have said, even the strange things")
    print(f"  new digits: {right(net, tx, ty):.1%} right")

    print("\nA spy")
    print(f"  one person from inside, one from outside: the spy finds the right one in {spy(net, (x, y), (ox, oy)):.0%}")

    print("\nWith the library")
    print("  noise   can leak out   new digits right   the spy")
    for noise in (0.5, 1.0, 2.0, 5.0):
        safe, leaks = learn_privately(x, y, noise)
        print(f"  {noise:>5}   {leaks:>12.1f}   {right(safe, tx, ty):>16.1%}   {spy(safe, (x, y), (ox, oy)):>7.0%}")

    print("\nMore people")
    for n in (75, 150, 600):
        safe, leaks = learn_privately(x[:n], y[:n], 1.0, 20 * 600 // n if n < 600 else 20)
        print(f"  {n:>3} people: {leaks:>5.1f} can leak out, {right(safe, tx, ty):.1%} right")


if __name__ == "__main__":
    main()
