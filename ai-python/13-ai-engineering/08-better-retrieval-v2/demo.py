"""Follows the guests of a small restaurant to a waiter who takes a second look."""

from kitchen import MEANT, NAMES, NUMBERS, by_meaning, by_words, careful, score, together


def line(way) -> str:
    return f"wishes {score(way, MEANT)} of {len(MEANT)}, numbers {score(way, NUMBERS)} of {len(NUMBERS)}"


def main() -> None:
    print("Two ready-made searches")
    print(f"  by words:   {line(by_words)}")
    print(f"  by meaning: {line(by_meaning)}")

    print("\nJoin the lists")
    print(f"  together:   {line(together)}")

    print("\nThe waiter takes a second look")
    q = "a dessert without chocolate"
    print(f"  the guest says: {q}")
    print(f"  the shortlist: {', '.join(NAMES[i] for i in together(q)[:4])}")
    print(f"  the waiter chooses: {NAMES[careful(q)[0]]}")
    print(f"  careful:    {line(careful)}")

    print("\nHow long is the shortlist")
    for n in (1, 2, 4, 8):
        print(f"  {n} dishes: {line(lambda q, n=n: careful(q, n))}")

    print("\nWhere it is still wrong")
    for q, fits in MEANT + NUMBERS:
        if (got := NAMES[careful(q)[0]]) not in fits:
            print(f"  {q}: {got}, on the shortlist: {', '.join(NAMES[i] for i in together(q)[:4])}")


if __name__ == "__main__":
    main()
