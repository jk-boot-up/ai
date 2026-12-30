"""Follows a change to a help desk, from a good feeling to a well-founded decision."""

from exam import ANSWERS, NEW, OLD, SUBJECTS, agrees, best_of, between, by_subject, careful, contains, exactly, luck, misled, only_one, sit


def main() -> None:
    print("It feels better")
    print(f"  the new version is really better: right in {sum(NEW.values()) / 4:.0%} in place of {sum(OLD.values()) / 4:.0%}")
    for n in (4, 40, 400):
        print(f"  an exam with {n:>3} questions does not show it in {misled(n):.0%} of all cases")

    old, new = sit(OLD, 1000, 5, 0), sit(NEW, 1000, 5, 1)
    lost, won = only_one(old, new)
    print("\nThe same questions for both")
    print(f"  1,000 questions: old {old.mean():.0%} right, new {new.mean():.0%} right")
    print(f"  only the new one was right {won} times, only the old one {lost} times")

    low, high = between(old, new)
    print("\nWas it luck")
    print(f"  a coin would do that in {luck(old, new):.1%} of all cases")
    print(f"  the new one is better by between {low * 100:.0f} and {high * 100:.0f} points")
    print(f"  with only the first 40 questions: a coin would do that in {luck(old[:40], new[:40]):.0%} of all cases")

    print("\nWhere did it get worse")
    a, b = by_subject(old), by_subject(new)
    for s in SUBJECTS:
        print(f"  {s:<9} {a[s]:.0%} -> {b[s]:.0%}")

    print("\nWho marks the exam")
    for name, e in (("exactly the same text", exactly), ("contains the text", contains), ("careful rules", careful)):
        print(f"  {name:<22} agrees with a person in {agrees(e):>2} of {len(ANSWERS)} answers")

    print("\nTried too often")
    first, fresh = best_of(50)
    print("  50 changes that change nothing, all of them right in 70%")
    print(f"  the best one gets {first:.0%} in the exam, and {fresh:.0%} in a fresh one")


if __name__ == "__main__":
    main()
