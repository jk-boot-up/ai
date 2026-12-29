"""Follows somebody who looks for a flat, and wants to know what a fair price is."""

import random

from line import Line, downhill, exact, explained, loss


def flats(n: int, rng: random.Random) -> tuple[list[float], list[float]]:
    """Size in square metres, and the price in thousands: 3 for each square metre, plus 40, plus or minus something."""
    sizes = [rng.randint(30, 120) for _ in range(n)]
    return sizes, [round(3 * x + 40 + rng.gauss(0, 25)) for x in sizes]


def main() -> None:
    sizes, prices = flats(20, random.Random(4))
    print("Twenty flats")
    for x, y in list(zip(sizes, prices, strict=True))[:4]:
        print(f"  {x:>3} square metres: {y} thousand")

    print("\nHow wrong is a line")
    for line in (Line(0, 250), Line(2, 100), Line(3, 40)):
        print(f"  {line.slope:g} for each square metre, plus {line.start:g}: loss {loss(line, sizes, prices):,.0f}")

    best = exact(sizes, prices)
    print("\nThe best line")
    print(f"  {best.slope:.2f} for each square metre, plus {best.start:.0f}: loss {loss(best, sizes, prices):,.0f}")
    print(f"  usually wrong by about {loss(best, sizes, prices) ** 0.5:.0f} thousand; it explains {explained(best, sizes, prices):.0%} of the differences")

    print("\nThe same line, found downhill")
    lines = downhill(sizes, prices)
    for step in (0, 1, 3, 10, 30, 200):
        print(f"  after {step:>3} steps: {lines[step].slope:.2f} for each square metre, plus {lines[step].start:>4.0f}, loss {loss(lines[step], sizes, prices):>8,.0f}")

    print("\nA fair price")
    print(f"  a flat with 75 square metres: about {best.price(75):.0f} thousand")
    print(f"  a flat with 0 square metres: {best.price(0):.0f} thousand, which is nonsense")

    print("\nOne palace")
    spoiled = exact([*sizes, 110], [*prices, 2000])
    print(f"  one flat for 2,000 thousand is added: {spoiled.slope:.2f} for each square metre; 75 square metres now cost {spoiled.price(75):.0f}")


if __name__ == "__main__":
    main()
