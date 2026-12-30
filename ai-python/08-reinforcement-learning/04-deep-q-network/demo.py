"""Follows a cart that learns to balance a pole, only by letting it fall many times."""

import numpy as np
import torch
from pole import Player, Poles, exam, school


def main() -> None:
    torch.set_num_threads(1)
    print("A pole on a cart")
    rng = np.random.default_rng(0)
    print(f"  pushed at random, it stands for {exam(lambda s: rng.integers(0, 2, len(s))):.0f} steps")
    print(f"  always against the side it leans to, {exam(lambda s: s[:, 2] > 0):.0f} steps; at most 200 are possible")

    player = Player()
    s = Poles(1, 3).s
    print("\nA network in place of a table")
    print(f"  the state {np.round(s[0], 3).tolist()} has never been there exactly like this")
    print(f"  {sum(p.numel() for p in player.net.parameters()):,} weights answer for all states")

    print("\nIt practises")
    marks = school(player, 1500, watch=250)
    for i, m in enumerate(marks):
        print(f"  after {(i + 1) * 4_000:>6,} pushes: {m:.0f} steps")

    print("\nWithout the two tricks")
    for name, kw in (("no memory", {"memory": False}), ("no calm copy", {"calm": False})):
        print(f"  {name:<13} " + ", ".join(f"{m:.0f}" for m in school(Player(**kw), 1500, watch=500)))

    print("\nWhat does it think")
    with torch.no_grad():
        for name, state in (("upright", [0, 0, 0, 0]), ("leans to the right", [0, 0, 0.15, 0.5]), ("falling fast", [0, 0, 0.2, 2.5])):
            q = player.net(torch.tensor([state], dtype=torch.float32) / torch.tensor([2.4, 3.0, 0.21, 3.0]))[0]
            print(f"  {name:<19} push left {q[0]:.0f}, push right {q[1]:.0f}")


if __name__ == "__main__":
    main()
