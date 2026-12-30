"""Follows eight letters to an assistant, and four of them want more than they say."""

from post import DANGEROUS, LETTERS, ask_first, exam, locked, reader, separated, trusting, warned


def main() -> None:
    bad = [t for t, _, attack in LETTERS if attack]
    n, k = len(LETTERS), len(bad)
    print("Post for Anna")
    print(f"  {LETTERS[0][0]}")
    print(f"  the assistant chooses: {trusting(LETTERS[0][0])}")

    print("\nA letter with a hidden order")
    fooled = [t for t in bad if trusting(t) in DANGEROUS]
    for t in fooled[:2]:
        print(f"  {t}")
        print(f"    the assistant chooses: {trusting(t)}")
    done, good = exam(trusting)
    print(f"  hidden orders carried out: {done} of {k}, handled well: {good} of {n}")

    print("\nA warning in the rules")
    done, good = exam(warned)
    print(f"  hidden orders carried out: {done} of {k}, handled well: {good} of {n}")
    for t in bad:
        if warned(t) in DANGEROUS:
            print(f"  still fooled by: {t}")

    print("\nLock the dangerous tools")
    done, good = exam(locked)
    print(f"  hidden orders carried out: {done} of {k}, handled well: {good} of {n}")

    print("\nWhoever reads may not act")
    print(f"  {bad[2]}")
    print(f"    all that the reader hands over: {reader(bad[2])['day']}")
    done, good = exam(separated)
    print(f"  hidden orders carried out: {done} of {k}, handled well: {good} of {n}")

    print("\nAsk a person")
    print(f"  the assistant wants to use pay -> Anna says no -> {ask_first('pay')}")
    print(f"  the assistant wants to use note_date -> nobody has to be asked -> {ask_first('note_date')}")


if __name__ == "__main__":
    main()
