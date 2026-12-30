"""Follows a robot on slippery ground that wants to reach its goal and not fall into the hole."""

import random

from grid import Grid, best_ways, drawing, policy_iteration, value_iteration, walk


def show(g: Grid, v: dict) -> None:
    for r, row in enumerate(g.plan):
        print("  " + " ".join(" ####" if x == "#" else f"{v[r, c]:>5.2f}" for c, x in enumerate(row)))


def main() -> None:
    g = Grid()
    print("The world of the robot")
    for row in g.plan:
        print(f"  {' '.join(row)}")
    print(f"  it wants to go right: {', '.join(f'{p:.0%} to {to}' for p, to in g.outcomes((3, 0), 'right'))}")

    v, rounds, history = value_iteration(g)
    print("\nThe good news spreads")
    for i in (1, 2, 4):
        print(f"  after {i} round{'s' if i > 1 else ''}: the start is worth {history[i][g.start]:.2f}, the square before the goal {history[i][3, 2]:.2f}")
    print(f"  after {rounds} rounds nothing changes any more:")
    show(g, v)

    plan = best_ways(g, v)
    print("\nFollow the best neighbour")
    for row in drawing(g, plan):
        print(f"  {' '.join(row)}")

    print("\nA thousand walks")
    r = random.Random(0)
    done = [walk(g, plan, r) for _ in range(1000)]
    print(f"  reaches the goal in {sum(ok for ok, _ in done) / 10:.1f}% of the walks, after {sum(n for ok, n in done if ok) / sum(ok for ok, _ in done):.1f} steps")

    print("\nHow slippery is it")
    for slip in (0.0, 0.2, 0.6):
        h = Grid(slip=slip)
        p = best_ways(h, value_iteration(h)[0])
        r = random.Random(0)
        good = sum(walk(h, p, r)[0] for _ in range(1000)) / 10
        print(f"  slides in {slip:>4.0%} of the steps: before the goal it goes {p[3, 2]:<5}, beside the hole {p[2, 2]:<5}; {good:.1f}% arrive")

    print("\nThe other way round")
    other, n = policy_iteration(g)
    print(f"  improving a plan takes only {n} rounds; the same plan: {drawing(g, other) == drawing(g, plan)}")


if __name__ == "__main__":
    main()
