"""Follows a habit with only four weights that learns to balance a pole."""

import numpy as np
from habit import Habit, learn, still_to_come


def main() -> None:
    h = Habit()
    print("A habit, not a table")
    s = np.array([[0.0, 0.0, 0.1, 0.0]])
    print(f"  the pole leans to the right; pushes to the right with {h.chance(s)[0]:.0%}")

    print("\nMore of what went well")
    print(f"  a push to the right moves the weights by {(np.round(h.more_of_it(s, np.array([True]))[0], 2) + 0.0).tolist()}")
    print(f"  a push to the left by {(np.round(h.more_of_it(s, np.array([False]))[0], 2) + 0.0).tolist()}")

    print("\nWhat came afterwards")
    print(f"  a game of 5 steps: {np.round(still_to_come(5, 0.98), 2).tolist()}")

    print("\nIt learns")
    history = learn(h)
    for i in (1, 5, 10, 20, 40):
        print(f"  round {i:>2}: the pole stands for {history[i - 1]:>5.1f} steps")
    print(f"  now it pushes to the right with {h.chance(s)[0]:.0%} if the pole leans to the right")
    print(f"  the weights: place {h.w[0]:.1f}, speed {h.w[1]:.1f}, angle {h.w[2]:.1f}, speed of the angle {h.w[3]:.1f}")

    print("\nBetter than what")
    for compare in (False, True):
        runs = [learn(Habit(s), 10, compare=compare, seed=s) for s in range(5)]
        end = [np.mean(r[-3:]) for r in runs]
        print(f"  {'compared with the average' if compare else 'everything counts as good':<26} {np.mean(end):>5.0f} steps after 10 rounds; the worst of five {min(end):.0f}")


if __name__ == "__main__":
    main()
