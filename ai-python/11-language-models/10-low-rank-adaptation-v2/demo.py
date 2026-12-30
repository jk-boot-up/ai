"""Follows one model that puts on a different cap for each customer."""

import copy

import torch
from addon import CODES, Model, count, learn, prepare, put_on, right


def main() -> None:
    torch.set_num_threads(2)
    base = Model()
    learn(base, 0, 600)
    print("The main job")
    print(f"  {count(base)[0]:,} weights; {right(base, 0):.0%} right with its own code")
    print("  with the codes of three customers: " + ", ".join(f"{right(base, k):.0%}" for k in (1, 2, 3)))
    print(f"  the customers have changed {int((CODES[1] != CODES[0]).sum())} of 20 letters each")

    full = copy.deepcopy(base)
    learn(full, 1, 250, 0.002, examples=200)
    print("\nRebuild everything")
    print(f"  all weights learn from 200 examples: {right(full, 1):.0%} right for the customer, and in the main job {right(full, 0):.0%}")

    m = copy.deepcopy(base)
    holders = prepare(m)
    print("\nA cap for each customer")
    for k, name in ((1, "anna"), (2, "bruno"), (3, "carla")):
        for h in holders:
            h.add(name, 4, 8.0)
        put_on(holders, name)
        for h in holders:
            for other, cap in h.caps.items():
                cap.requires_grad_(other == name)
        learn(m, k, 250, 0.01, examples=200)
        print(f"  {name:<6} {count(m)[1]:,} weights learn: {right(m, k):.0%} right")

    print("\nChange caps")
    for name in ("", "anna", "bruno", "carla"):
        put_on(holders, name)
        print(f"  {name or 'no cap':<6} " + ", ".join(f"code {j}: {right(m, j):>4.0%}" for j in range(4)))

    cap = sum(p.numel() for h in holders for p in h.caps["anna"].parameters())
    print("\nHow much room")
    print(f"  three whole models {3 * count(base)[0]:,} weights; one model and three caps {count(base)[0] + 3 * cap:,}")
    print("  for a model with 7 billion weights: 14,000 MB, and a cap about 30 MB")


if __name__ == "__main__":
    main()
