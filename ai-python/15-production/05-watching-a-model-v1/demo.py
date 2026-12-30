"""Follows a model through a year in which the world changes twice."""

import numpy as np
from guard import Guard, Model, false_alarms, week


def main() -> None:
    past = [week(w) for w in range(8)]
    x, y = np.concatenate([a for a, _ in past]), np.concatenate([b for _, b in past])
    model, guard = Model().learn(x, y), Guard(x)
    print("A good start")
    print(f"  learned from {len(x):,} orders in 8 weeks")
    print(f"  in week 10, {model.right(*week(10)):.0%} are right")

    print("\nCompare with last year")
    for w in (10, 20):
        print(f"  week {w}: " + ", ".join(f"{k} {v:.2f}" for k, v in guard.look(week(w)[0]).items()) + f", alarm: {', '.join(guard.alarm(week(w)[0])) or 'none'}")

    print("\nAn alarm is not yet a disaster")
    print(f"  week 20, with younger customers: {model.right(*week(20)):.0%} are right")

    print("\nThe silent change")
    print(f"  week 30 compared with week 29: {', '.join(Guard(week(29)[0]).alarm(week(30)[0])) or 'no alarm'}")
    print(f"  but only {model.right(*week(30)):.0%} are right, in place of {model.right(*week(29)):.0%}")
    print("  parcels come back after 3 weeks, so this is known in week 33")

    print("\nLearn again")
    new = [week(w) for w in range(30, 34)]
    fresh = Model().learn(np.concatenate([a for a, _ in new]), np.concatenate([b for _, b in new]))
    print(f"  week 36, the old model: {model.right(*week(36)):.0%} right")
    print(f"  week 36, a new one from weeks 30 to 33: {fresh.right(*week(36)):.0%} right")

    print("\nA guard who shouts too often")
    for n in (30, 100, 500):
        print(f"  {n:>3} orders a week: false alarm in {false_alarms(guard, n):.0%} of the quiet weeks")


if __name__ == "__main__":
    main()
