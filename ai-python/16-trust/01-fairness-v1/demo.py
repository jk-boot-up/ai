"""Follows two neighbours from the hill and the valley to the same bank."""

from loans import Clerk, audit, fair_limits, old_decisions, people, profit


def show(yes, p) -> None:
    for name, a in audit(yes, p).items():
        print(f"  {name:<7} {a['yes']:.0%} get a loan, of the good payers {a['good']:.0%}")


def main() -> None:
    old, now = people(), people(seed=5)
    print("Two parts of a town")
    for name, g in (("hill", ~now["valley"]), ("valley", now["valley"])):
        print(f"  {name:<7} {g.sum():>6,} people, {now['pays'][g].mean():.0%} of them pay back")

    said = old_decisions(old)
    copy = Clerk(["savings", "income", "valley"]).learn(old, said)
    print("\nLearned from old decisions")
    show(copy.points(now) > 0.5, now)

    blind = Clerk(["savings", "income", "street"]).learn(old, said)
    print("\nJust leave out the group")
    show(blind.points(now) > 0.5, now)

    honest = Clerk(["savings", "income", "valley"]).learn(old, old["pays"])
    print("\nAsk the right question")
    show(honest.points(now) > 0.6, now)

    without = Clerk(["savings", "income"]).learn(old, old["pays"])
    points = without.points(now)
    equal = fair_limits(points, now, 0.75)
    print("\nThe same chance for good payers")
    show(equal, now)

    print("\nWhat does it cost")
    print("  earned with a hundred people")
    for name, yes in (("the copy of the clerks", copy.points(now) > 0.5), ("the group left out", blind.points(now) > 0.5),
                      ("the right question", honest.points(now) > 0.6), ("the same chance", equal)):
        print(f"  {name:<24} {profit(yes, now):>5.1f}")


if __name__ == "__main__":
    main()
