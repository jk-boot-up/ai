"""Follows a camera above a street that must find every car."""

import torch
from street import CELLS, Finder, answers, boxes_of, check, find, learn, only_the_best, overlap, street


def show(box: torch.Tensor) -> str:
    x, y, w, h = box.tolist()
    return f"middle ({x:.0f}, {y:.0f}), {w:.0f} wide, {h:.0f} high"


def main() -> None:
    torch.set_num_threads(1)
    X, boxes = street(1200, 0)
    X_new, boxes_new = street(200, 1)
    print("A camera above the street")
    print(f"  {len(X):,} photos with {sum(map(len, boxes)):,} cars; every photo is cut into {CELLS} x {CELLS} cells")
    print(f"  only {answers(boxes)[:, 0].mean():.1%} of the cells hold the middle of a car")

    print("\nHow well do two boxes fit")
    a = torch.tensor([[20.0, 20, 10, 10]])
    for text, b in (("the same box", [20.0, 20, 10, 10]), ("moved by a fifth", [22.0, 20, 10, 10]), ("moved by half", [25.0, 20, 10, 10]), ("somewhere else", [40.0, 40, 10, 10])):
        print(f"  {text:<17} {overlap(a, torch.tensor([b])).item():.2f}")

    net = Finder()
    h = learn(net, X, boxes)
    print("\nIt learns")
    print(f"  {sum(p.numel() for p in net.parameters()):,} weights; mistake {h[0]:.2f} -> {h[-1]:.3f}")

    print("\nA new street")
    i = max(range(20), key=lambda k: len(boxes_new[k]))
    found, sure = find(net, X_new[i])
    print(f"  there are {len(boxes_new[i])} cars")
    for b, s in zip(found, sure, strict=True):
        print(f"  found: {show(b)}, {s:.0%} sure, fits {overlap(b[None], boxes_new[i]).max():.2f}")

    print("\nSeveral boxes for one car")
    with torch.no_grad():
        raw = [boxes_of(o, 0.5) for o in net(X_new)]
    print(f"  {sum(len(b) for b, _ in raw)} boxes in 200 streets; after keeping only the best on each car {sum(len(only_the_best(b, s)) for b, s in raw)}; true cars {sum(map(len, boxes_new))}")

    print("\nHow sure must it be")
    for least in (0.1, 0.5, 0.95):
        good, got = check(net, X_new, boxes_new, least)
        print(f"  at least {least:.0%} sure: {good:.0%} of the reports are cars, {got:.0%} of the cars were found")


if __name__ == "__main__":
    main()
