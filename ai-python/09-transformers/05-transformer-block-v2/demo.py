"""Follows a brick that has to look and to think, and takes its parts away one by one."""

import torch
from block import SECRET, Block, Tower, learn, recipes, right


def main() -> None:
    torch.set_num_threads(1)
    x, y = recipes(1)
    print("Look and think")
    print(f"  ingredients  {' '.join(map(str, x[0, :8].tolist()))}")
    print(f"  what is made {' '.join(map(str, y[0, :8].tolist()))}")
    print(f"  for example, {x[0, 0]}, {x[0, 1]} and {x[0, 2]} make {y[0, 2]}; there are {SECRET.numel()} recipes, and nobody tells them")

    print("\nTake something out")
    for without in ("", "looking", "thinking"):
        net = Tower(1, without=without)
        learn(net)
        print(f"  {'without ' + without if without else 'one complete brick':<20} {right(net):>5.0%} right")

    print("\nStack them high")
    for without in ("", "shortcuts"):
        for floors in (2, 8):
            net = Tower(floors, 32, without=without)
            learn(net, 150)
            print(f"  {floors} bricks {'without ' + without if without else 'complete':<18} {right(net):>5.0%} right")

    print("\nHow large is a brick")
    for name, size, floors in (("this one", 48, 1), ("a small language model", 768, 12), ("a large one", 4096, 32)):
        with torch.device("meta"):
            n = sum(p.numel() for p in Block(size, without="").parameters())
        print(f"  {name:<23} {size:>5} numbers for each word, {n:>11,} weights in a brick, {floors:>2} bricks: {n * floors:>13,}")


if __name__ == "__main__":
    main()
