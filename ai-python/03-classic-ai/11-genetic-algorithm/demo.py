"""Follows a hiker who lets a rucksack pack itself, generation after generation."""

import random

from rucksack import Thing, child, evolve, exact, value

THINGS = [Thing(*t) for t in (("tent", 25, 60), ("sleeping bag", 15, 45), ("stove", 12, 25), ("water", 20, 55), ("food", 18, 50), ("camera", 9, 20), ("book", 6, 8), ("jacket", 11, 35), ("torch", 3, 15), ("map", 1, 14),
                              ("pan", 10, 12), ("rope", 14, 16), ("first aid", 4, 28), ("knife", 2, 13), ("chair", 22, 18), ("towel", 5, 11), ("guitar", 28, 30), ("sun cream", 2, 9), ("boots", 16, 24), ("radio", 8, 10))]
LIMIT = 100


def names(packing) -> str:
    return ", ".join(t.name for t, packed in zip(THINGS, packing, strict=True) if packed)


def weight(packing) -> int:
    return sum(t.weight for t, packed in zip(THINGS, packing, strict=True) if packed)


def main() -> None:
    print("Twenty things and one rucksack")
    print(f"  together they weigh {sum(t.weight for t in THINGS)}, and the rucksack holds {LIMIT}")
    print(f"  ways to pack: {2 ** len(THINGS):,}")

    rng = random.Random(2)
    print("\nTwo parents and a child")
    mother, father = tuple(i < 4 for i in range(8)), tuple(i >= 4 for i in range(8))
    kid = child(mother, father, rng, 0)
    for name, p in (("mother", mother), ("father", father), ("child", kid)):
        print(f"  {name:<7}{' '.join('1' if x else '0' for x in p)}")

    best = evolve(THINGS, LIMIT, 40, 60, random.Random(1))
    print("\nGeneration after generation")
    for g in (0, 1, 2, 5, 10, 20, 39):
        print(f"  after {g:>2} generations: value {value(best[g], THINGS, LIMIT)}")

    print("\nThe rucksack at the end")
    print(f"  {names(best[-1])}")
    print(f"  weight {weight(best[-1])}, value {value(best[-1], THINGS, LIMIT)}; the best there is: {exact(THINGS, LIMIT)}")

    print("\nWithout small changes")
    for change in (0.0, 0.05, 0.5):
        ends = [value(evolve(THINGS, LIMIT, 40, 60, random.Random(s), change)[-1], THINGS, LIMIT) for s in range(10)]
        print(f"  chance of a change {change:<4}: on average {sum(ends) / len(ends):.1f} in 10 runs, the best was found {ends.count(exact(THINGS, LIMIT))} times")


if __name__ == "__main__":
    main()
