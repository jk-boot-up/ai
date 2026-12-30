"""Follows a network that reads names of flowers and stones letter by letter, and then invents its own."""

import torch
from reader import KINDS, Sorter, Writer, learn, names, right, sort_loss


def main() -> None:
    torch.set_num_threads(1)
    data = names(300, 0)
    known = {w for w, _ in data}
    new = [p for p in names(600, 1) if p[0] not in known]
    print("Flowers and stones")
    print("  " + ", ".join(f"{w} ({KINDS[y]})" for w, y in data[:6]))

    print("\nDifferent lengths")
    lengths = [len(w) for w, _ in data[:32]]
    print(f"  a handful of 32 names has {min(lengths)} to {max(lengths)} letters; filled up {32 * max(lengths)} places, really read {sum(lengths)}")

    net = Sorter()
    print("\nIt learns to sort")
    print(f"  before: {right(net, new):.0%} of {len(new)} unknown names right")
    learn(net, data, lambda part: sort_loss(net, part))
    print(f"  after:  {right(net, new):.0%} right")
    for w in ("rosenia", "graniton", "violite"):
        p = net([w]).softmax(1)[0]
        print(f"  {w}: {KINDS[int(p.argmax())]}, {p.max():.0%}")

    print("\nLetter by letter")
    print("  " + ", ".join(f"{'basalite'[: i + 1]} {net(['basalite'[: i + 1]]).softmax(1)[0, 1]:.0%}" for i in range(8)) + " (stone)")

    print("\nIt invents names")
    stones = [w for w, y in data if y == 1]
    pen = Writer()
    g = torch.Generator().manual_seed(1)
    print("  before: " + ", ".join(pen.invent(g) for _ in range(4)))
    h = learn(pen, stones, pen.loss, rounds=30)
    made = [pen.invent(g) for _ in range(200)]
    print(f"  surprise {h[0]:.2f} -> {h[-1]:.2f}")
    print("  after:  " + ", ".join(dict.fromkeys(made[:8])))
    print(f"  {sum(w not in known for w in made) / 200:.0%} of 200 invented names were not in the list")


if __name__ == "__main__":
    main()
