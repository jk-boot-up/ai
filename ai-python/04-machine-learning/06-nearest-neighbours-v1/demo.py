"""Follows somebody at a market in a foreign country, with a strange fruit in the hand."""

import random

from fruit import Known, Scale, guess, nearest, right

KINDS = {"lemon": ((110, 2.0), (25, 0.8)), "peach": ((150, 7.5), (30, 0.9)), "mango": ((210, 7.0), (45, 1.1))}


def market(n: int, seed: int) -> list[Known]:
    rng = random.Random(seed)
    out = []
    for i in range(n):
        name = list(KINDS)[i % 3]
        (w, s), (dw, ds) = KINDS[name]
        out.append(Known((round(rng.gauss(w, dw)), round(min(10, max(0, rng.gauss(s, ds))), 1)), name))
    return out


def scaled(known: list[Known], scale: Scale) -> list[Known]:
    return [Known(scale.apply(item.fruit), item.name) for item in known]


def main() -> None:
    known, new = market(90, 1), market(600, 2)
    print("Ninety known fruits")
    for item in known[:3]:
        print(f"  {item.name:<6} {item.fruit[0]:>4} grams, sweetness {item.fruit[1]}")

    strange = (178, 7.2)
    scale = Scale.of(known)
    print(f"\nA strange fruit: {strange[0]} grams, sweetness {strange[1]}")
    for item in nearest(scaled(known, scale), scale.apply(strange), 5):
        original = known[scaled(known, scale).index(item)]
        print(f"  like this one: {original.name:<6} {original.fruit[0]:>4} grams, sweetness {original.fruit[1]}")
    print(f"  so it is probably a {guess(scaled(known, scale), scale.apply(strange), 5)}")

    print("\nGrams drown the sweetness")
    print(f"  as it is: {right(known, new, 5):.0%} right; on one scale: {right(scaled(known, scale), scaled(new, scale), 5):.0%} right")

    print("\nHow many neighbours to ask")
    for k in (1, 5, 15, 45, 89):
        print(f"  {k:>2} neighbours: {right(scaled(known, scale), scaled(new, scale), k):.0%} right")

    print("\nNo learning, but slow answers")
    for n in (100, 10_000, 1_000_000):
        print(f"  {n:>9,} known fruits: {n:>9,} distances for every single question")


if __name__ == "__main__":
    main()
