"""Follows twenty answers to an examiner that is a language model itself."""

from judge import ANSWERS, PAIRS, PERSON, agreement, by_feeling, by_place, luck, marks, with_the_solution


def main() -> None:
    q, want, got, _ = ANSWERS[0]
    print("Twenty answers")
    print(f"  {q} {got}")
    print(f"  the solution says: {want}")
    print(f"  a person has marked all {len(ANSWERS)}: {sum(PERSON)} are right, {len(PERSON) - sum(PERSON)} are wrong")

    feeling, solution = marks(by_feeling), marks(with_the_solution)
    print("\nAn examiner with a good feeling")
    print(f"  agrees with the person in {sum(a == b for a, b in zip(feeling, PERSON, strict=True))} of {len(ANSWERS)}, beyond chance: {agreement(feeling, PERSON):.2f}")
    print(f"  it calls {sum(feeling)} answers right, and {len(feeling) - sum(feeling)} wrong")

    print("\nGive it the solution")
    print(f"  agrees with the person in {sum(a == b for a, b in zip(solution, PERSON, strict=True))} of {len(ANSWERS)}, beyond chance: {agreement(solution, PERSON):.2f}")
    for a, s in zip(ANSWERS, solution, strict=True):
        if s != a[3]:
            print(f"    says {'right' if s else 'wrong'}: {a[2]}")

    print("\nWhoever comes first")
    first, same = by_place()
    print(f"  {len(PAIRS)} pairs of equally good answers, each shown both ways round")
    print(f"  the first place wins {first} of {2 * len(PAIRS)} times")
    print(f"  the same answer wins both times in {same} of {len(PAIRS)} pairs")

    print("\nReady-made statistics")
    for new, old in ((153, 96), (12, 8)):
        print(f"  only the new one right {new} times, only the old one {old} times: luck in {luck(new, old):.2%} of all cases")


if __name__ == "__main__":
    main()
