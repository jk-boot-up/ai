"""Follows a lemonade stand that asks what would raise its profit, and lets the numbers answer by themselves."""

import random

from engine import Number, neuron

SWITCHES = [((0.0, 0.0), -1.0), ((0.0, 1.0), 1.0), ((1.0, 0.0), 1.0), ((1.0, 1.0), -1.0)]


def profit(price: Number, lemons: Number) -> Number:
    """Fewer people buy if it is expensive, and more if it tastes of lemon."""
    guests = 40 - price * 10 + lemons * 4
    return guests * (price - lemons * 0.3)


def network(weights: list[Number], x: tuple[float, float]) -> Number:
    """Three hidden neurons and one at the end."""
    hidden = [neuron(weights[i * 3 : i * 3 + 3], list(x)) for i in range(3)]
    w = weights[9:]
    return (hidden[0] * w[0] + hidden[1] * w[1] + hidden[2] * w[2] + w[3]).tanh()


def main() -> None:
    price, lemons = Number(2), Number(3)
    result = profit(price, lemons)
    print("A lemonade stand")
    print(f"  price {price.value:g}, {lemons.value:g} lemons in a jug: profit {result.value:.0f}")

    print("\nA number with a memory")
    print(f"  the profit was made with {result.how!r} from {', '.join(f'{n.value:.1f}' for n in result.made_from)}")
    print(f"  behind it are {len(result.history())} numbers")

    result.backward()
    print("\nAsk all of them at once")
    print(f"  one more on the price: {price.slope:+.1f}; one more lemon: {lemons.slope:+.1f}")
    print(f"  tried out: a price of 2.01 changes the profit by {profit(Number(2.01), Number(3)).value - result.value:+.3f}")

    print("\nWalk uphill")
    p, n = 2.0, 3.0
    for i in range(301):
        a, b = Number(p), Number(n)
        out = profit(a, b)
        out.backward()
        if i in (0, 10, 50, 300):
            print(f"  after {i:>3} steps: price {p:.2f}, lemons {n:.2f}, profit {out.value:.1f}")
        p, n = p + 0.02 * a.slope, min(6.0, max(0.0, n + 0.02 * b.slope))

    print("\nA number that is used twice")
    x = Number(3)
    y = x * x + x
    y.backward()
    print(f"  x times x plus x at 3: slope {x.slope:.0f}, because 3 and 3 and 1 come back")

    rng = random.Random(1)
    weights = [Number(rng.uniform(-1, 1)) for _ in range(13)]
    print("\nA network learns with it")
    for i in range(401):
        total = sum(((network(weights, x) - t) ** 2 for x, t in SWITCHES), Number(0))
        total.backward()
        if i in (0, 50, 400):
            print(f"  after {i:>3} rounds: mistake {total.value:.3f}, made of {len(total.history())} numbers")
        for w in weights:
            w.value -= 0.1 * w.slope
    print(f"  answers: {', '.join(f'{network(weights, x).value:+.2f}' for x, _ in SWITCHES)}")


if __name__ == "__main__":
    main()
