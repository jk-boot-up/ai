"""Follows a robot that has to pack a suitcase, and must first find out in which order."""

from robot import check, plan, suitcase_actions

THINGS = ["shirt", "book"]
START = frozenset({"suitcase closed", "shirt dirty", "book clean"})
GOAL = frozenset({"shirt packed", "book packed", "suitcase closed"})


def main() -> None:
    actions = suitcase_actions(THINGS)
    print("What the robot sees and what it shall do")
    print(f"  now:  {', '.join(sorted(START))}")
    print(f"  goal: {', '.join(sorted(GOAL))}")

    print("\nWhat the robot can do")
    for action in actions[:5]:
        print(f"  {action.name:<20} needs: {', '.join(sorted(action.needs)) or 'nothing'}; then: {', '.join(sorted(action.adds))}")

    print("\nOnly some of it is possible now")
    print(f"  {', '.join(a.name for a in actions if a.possible(START))}")

    print("\nThe plan")
    steps, looked_at = plan(START, GOAL, actions)
    for action in steps:
        print(f"  {action.name}")
    print(f"  {len(steps)} steps, {looked_at} different worlds looked at, the plan works: {check(START, GOAL, steps)}")

    print("\nA plan in the wrong order")
    wrong = [steps[-1], *steps[:-1]]
    print(f"  close the suitcase before everything else: works: {check(START, GOAL, wrong)}")

    print("\nA goal that cannot be reached")
    impossible, looked_at = plan(START, GOAL | {"sun hat packed"}, actions)
    print(f"  a sun hat that is not in the house: {impossible}, after {looked_at} worlds")

    print("\nMore things to pack")
    for n in (2, 4, 6):
        names = [f"shirt {i}" for i in range(n)]
        start = frozenset({"suitcase closed", *(f"{name} dirty" for name in names)})
        goal = frozenset({"suitcase closed", *(f"{name} packed" for name in names)})
        steps, looked_at = plan(start, goal, suitcase_actions(names))
        print(f"  {n} dirty shirts: {len(steps)} steps, {looked_at:,} worlds")


if __name__ == "__main__":
    main()
