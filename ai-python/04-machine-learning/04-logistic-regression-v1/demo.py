"""Follows a telephone company that wants to know which customers will leave."""

import random

from leaving import Leaving, squash


def customers(n: int, seed: int) -> tuple[list[tuple[float, float]], list[bool]]:
    """Complaints this year (0 to 6), and years as a customer (0 to 10). Complaints drive people away, and years bind them."""
    rng = random.Random(seed)
    known = [(float(rng.randint(0, 6)), round(rng.uniform(0, 10), 1)) for _ in range(n)]
    return known, [rng.random() < squash(1.0 * c - 0.5 * y + 0.2) for c, y in known]


def main() -> None:
    known, left = customers(300, 1)
    new, new_left = customers(1000, 2)
    print("Three hundred customers")
    for (c, y), t in list(zip(known, left, strict=True))[:4]:
        print(f"  {c:.0f} complaints, {y:>4} years: {'left' if t else 'stayed'}")
    print(f"  {sum(left)} of {len(left)} have left")

    print("\nFrom any number to a chance")
    for z in (-5, -1, 0, 1, 5):
        print(f"  {z:>3} becomes {squash(z):.2f}")

    model = Leaving()
    print("\nLearning")
    model.learn(known, left, rate=0.1, steps=3000)
    for step in (0, 10, 100, 2999):
        print(f"  after {step:>4} steps: average surprise {model.losses[step]:.3f}")
    print(f"  each complaint {model.weights[0]:+.2f}, each year {model.weights[1]:+.2f}, start {model.start:+.2f}")

    print("\nThree customers")
    for c, y in ((5, 1), (3, 5), (0, 8)):
        print(f"  {c} complaints, {y} years: leaves with a chance of {model.chance((c, y)):.0%}")

    print("\nHow good is it")
    print(f"  on 1,000 new customers: {model.right(new, new_left):.0%} right; always saying \"leaves\": {sum(new_left) / len(new_left):.0%}")
    sure = [t for c, t in zip(new, new_left, strict=True) if model.chance(c) > 0.9]
    print(f"  of {len(sure)} customers with a chance above 90%, {sum(sure) / len(sure):.0%} have really left")

    print("\nWhom to call")
    for limit in (0.5, 0.2):
        called = [(t, model.chance(c) >= limit) for c, t in zip(new, new_left, strict=True)]
        found = sum(t for t, call in called if call)
        print(f"  call everybody above {limit:.0%}: {sum(call for _, call in called)} calls, {found} of {sum(new_left)} leavers reached")


if __name__ == "__main__":
    main()
