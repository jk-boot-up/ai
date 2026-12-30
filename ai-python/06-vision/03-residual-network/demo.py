"""Follows a message through a very tall office building, with and without a lift."""

import torch
from shortcut import Deep, digits, learn, leave_out, right


def main() -> None:
    torch.set_num_threads(1)
    X, y, X_new, y_new = digits()
    print("Deeper and deeper")
    nets = {}
    for blocks in (2, 8, 24):
        for shortcut in (False, True):
            net = nets[blocks, shortcut] = Deep(blocks, shortcut)
            h = learn(net, X, y)
            print(f"  {2 * blocks + 1:>2} layers, {'with shortcuts' if shortcut else 'plain':<15} surprise {h[-1]:.2f}, new digits {right(net, X_new, y_new):.0%}")

    print("\nThe same number of weights")
    a, b = (sum(p.numel() for p in nets[24, s].parameters()) for s in (False, True))
    print(f"  plain {a:,}, with shortcuts {b:,}")

    print("\nAn empty block")
    x = torch.rand(1, 8, 4, 4)
    for shortcut in (False, True):
        block = Deep(1, shortcut).blocks[0].eval()
        torch.nn.init.zeros_(block.two.weight)
        print(f"  {'with a shortcut' if shortcut else 'plain':<16} {'everything arrives' if torch.equal(block(x), x) else 'nothing arrives' if block(x).abs().sum() == 0 else 'something'}")

    print("\nLeave one block out")
    for shortcut in (False, True):
        net = nets[8, shortcut]
        marks = [leave_out(net, i, X_new, y_new) for i in range(8)]
        print(f"  {'with shortcuts' if shortcut else 'plain':<15} all blocks {right(net, X_new, y_new):.0%}, one missing {sum(marks) / 8:.0%} on average")


if __name__ == "__main__":
    main()
