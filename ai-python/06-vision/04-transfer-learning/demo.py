"""Follows a model that has seen thousands of faces, and now gets to know two pets."""

import torch
from pets import KINDS, adapt, learn, many_faces, model, right, your_pets


def main() -> None:
    torch.set_num_threads(1)
    X, y = many_faces(3000, 0)
    print("The large collection")
    print(f"  {len(y):,} faces of {len(KINDS)} kinds, for example with {KINDS[1]}, {KINDS[4]} or {KINDS[6]}")
    teacher = model(10)
    learn(teacher, X, y, 5)
    print(f"  after a long training: {right(teacher, *many_faces(500, 1)):.0%} of new faces right")

    X_new, y_new = your_pets(1000, 99)
    print("\nYour two pets")
    print("  both have a white beard; Mimi has pointed ears, Momo has round ones")
    body, head = (sum(p.numel() for p in part.parameters()) for part in adapt(teacher, 2))
    print(f"  the body has {body:,} weights, the new head only {head:,}")

    print("\nOnly a few photos")
    print("  photos       from zero    only the head    everything, gently")
    for n in (4, 10, 40, 200):
        marks = [0.0, 0.0, 0.0]
        for seed in range(3):
            few = your_pets(n, seed)
            for i, (net, body_rate) in enumerate(((model(2, seed), 0.003), (adapt(teacher, 2, seed), 0), (adapt(teacher, 2, seed), 0.0005))):
                learn(net, *few, 30 if n < 200 else 10, body=body_rate, seed=seed)
                marks[i] += right(net, X_new, y_new) / 3
        print(f"  {n:>6} {marks[0]:>14.0%} {marks[1]:>16.0%} {marks[2]:>21.0%}")

    print("\nDoes it still know the old faces")
    kept, wild = adapt(teacher, 2), adapt(teacher, 2)
    learn(kept, *your_pets(40, 0), 30, body=0)
    learn(wild, *your_pets(40, 0), 30, body=0.02)
    for name, net in (("body frozen", kept), ("large steps", wild)):
        net[1] = teacher[1]
        print(f"  {name:<12} {right(net, *many_faces(500, 1)):.0%} of the old faces right, with the old head put back")


if __name__ == "__main__":
    main()
