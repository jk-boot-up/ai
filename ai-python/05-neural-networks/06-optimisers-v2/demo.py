"""Lets the hikers race on a real mountain: a network that learns to read digits."""

import torch
from downhill import WAYS, digits, learn, network, schedule


def main() -> None:
    torch.set_num_threads(2)
    data = digits()
    print("A real mountain")
    print(f"  a network with {sum(p.numel() for p in network().parameters()):,} weights, {len(data[0]):,} digits to learn from")

    print("\nThe same race for all")
    for name, rate in (("plain steps", 0.05), ("rolling ball", 0.05), ("Adam", 0.003), ("AdamW", 0.003)):
        h, right = learn(name, rate, data)
        print(f"  {name:<13} loss {h[0]:.2f} after one round, {h[-1]:.3f} after ten; exam {right:.1%}")

    print("\nHow large may a step be")
    print("  loss after ten rounds" + "".join(f"{r:>10g}" for r in (0.0003, 0.003, 0.03, 0.3)))
    for name in ("plain steps", "Adam"):
        print(f"  {name:<21}" + "".join(f"{learn(name, r, data)[0][-1]:>10.3f}" for r in (0.0003, 0.003, 0.03, 0.3)))

    print("\nA plan for the steps")
    way = WAYS["Adam"](network().parameters(), 0.01)
    plan, sizes = schedule(way, 100, 10), []
    for _ in range(100):
        sizes.append(way.param_groups[0]["lr"])
        way.step()
        plan.step()
    print("  size of step 1, 10, 50 and 100: " + ", ".join(f"{sizes[i - 1]:.4f}" for i in (1, 10, 50, 100)))
    for with_plan in (False, True):
        runs = [learn("Adam", 0.01, data, plan=with_plan, seed=s) for s in range(3)]
        print(f"  {'with a plan' if with_plan else 'always 0.01':<12} loss {sum(h[-1] for h, _ in runs) / 3:.4f}, exam {sum(r for _, r in runs) / 3:.1%}")

    print("\nHow large a handful")
    for batch in (8, 32, 256):
        h, right = learn("Adam", 0.003, data, rounds=5, batch=batch)
        print(f"  {batch:>3} digits at once: loss {h[-1]:.3f} after five rounds, exam {right:.1%}")


if __name__ == "__main__":
    main()
