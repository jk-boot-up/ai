"""Follows a detective who finds out who ate the cake."""

from detective import backward, follows, forward, rule

FACTS = {"crumbs on the sofa", "window closed", "dog was in the garden", "Tom has chocolate on his sleeve"}
RULES = [rule(text) for text in (
    "window closed -> nobody came from outside",
    "nobody came from outside and dog was in the garden -> somebody in the family did it",
    "crumbs on the sofa -> the cake was eaten on the sofa",
    "Tom has chocolate on his sleeve -> Tom touched the cake",
    "Tom touched the cake and somebody in the family did it and the cake was eaten on the sofa -> Tom ate the cake",
    "Mia has chocolate on her sleeve -> Mia touched the cake",
)]


def main() -> None:
    print("What the detective sees")
    for fact in sorted(FACTS):
        print(f"  {fact}")

    print("\nFrom the facts to new facts")
    known, used = forward(FACTS, RULES)
    for r in used:
        print(f"  {' and '.join(sorted(r.needs))}\n    so: {r.gives}")

    print("\nFrom the question back to the facts")
    for line in backward("Tom ate the cake", FACTS, RULES):
        print(f"  {line}")

    print("\nWhat cannot be proved")
    print(f"  Mia touched the cake: {backward('Mia touched the cake', FACTS, RULES)}")
    print("  that does not mean that it is false, only that nothing here proves it")

    print("\nA wrong conclusion")
    print("  if it rains, the street is wet; the street is wet")
    names = ["it rains", "the street is wet"]
    print(f"  does it follow that it rains? {follows({'the street is wet'}, [rule('it rains -> the street is wet')], 'it rains', names)}")
    print(f"  and if it rains, does it follow that the street is wet? {follows({'it rains'}, [rule('it rains -> the street is wet')], 'the street is wet', names)}")

    print("\nTake one fact away")
    less, _ = forward(FACTS - {"dog was in the garden"}, RULES)
    print(f"  without knowing where the dog was: Tom ate the cake: {'Tom ate the cake' in less}")
    print(f"  known at the end: {len(known)} things with the dog, {len(less)} without")


if __name__ == "__main__":
    main()
