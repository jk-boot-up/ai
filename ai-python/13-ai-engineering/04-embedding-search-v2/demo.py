"""Follows the questions of hungry people to a model that has read a great deal."""

from pantry import QUESTIONS, RECIPES, Shelf, alike, places, score


def main() -> None:
    shelf = Shelf(RECIPES)
    print("A finished map")
    print(f"  {len(RECIPES)} recipes, each with {shelf.table.shape[1]} numbers, {places(['a'])[0].nbytes // 2:,} bytes for one of them")

    print("\nWords in a sentence")
    a, b, c = "She sat on the bank of the river.", "They were fishing at the water's edge.", "The bank raised its interest rates."
    print(f"  bank of a river, and the water's edge: {alike(a, b):.2f}")
    print(f"  bank of a river, and the bank with money: {alike(a, c):.2f}")

    print("\nHungry people")
    for q, _ in (QUESTIONS[0], QUESTIONS[4], QUESTIONS[3]):
        print(f"  {q}")
        print("    " + ", ".join(f"{n} {s:.2f}" for n, s in shelf.search(q)))

    print("\nHow often is it right")
    for n in (1, 3):
        print(f"  something fitting among the first {n}: {score(shelf, n)} of {len(QUESTIONS)}")
    for q, fits in QUESTIONS:
        if (got := shelf.search(q, 1)[0][0]) not in fits:
            print(f"    {q}: {got}")

    print("\nThe small word again")
    for q in ("a cake with chocolate", "a cake without chocolate"):
        print(f"  {q:<25} -> {', '.join(f'{n} {s:.2f}' for n, s in shelf.search(q, 2))}")
    print(f"  how alike are these two questions: {alike('a cake with chocolate', 'a cake without chocolate'):.2f}")

    print("\nFar away from everything")
    for q in (QUESTIONS[8][0], "how do I change a tyre"):
        n, s = shelf.search(q, 1)[0]
        print(f"  {q:<25} -> {n}, {s:.2f}")


if __name__ == "__main__":
    main()
