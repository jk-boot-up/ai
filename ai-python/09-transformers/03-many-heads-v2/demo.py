"""Follows readers of card rows who have to answer three questions at once."""

import torch
from readers import Readers, cards, learn, right


def main() -> None:
    torch.set_num_threads(1)
    x, y = cards(1)
    print("Three questions for each card")
    print(f"  colours {x[0, :8, 0].tolist()}, shapes {x[0, :8, 1].tolist()}")
    print(f"  shape on the card before     {y[0, :8, 0].tolist()}")
    print(f"  first shape with this colour {y[0, :8, 1].tolist()}")
    print(f"  colour at the beginning      {y[0, :8, 2].tolist()}")

    print("\nHow many readers")
    print("            before   same colour   beginning     all")
    nets = {}
    for heads in (1, 2, 4, 8):
        net = nets[heads] = Readers(heads)
        learn(net)
        m = right(net)
        print(f"  {heads} head{'s' if heads > 1 else ' '}   {m[0]:>5.0%}   {m[1]:>11.0%}   {m[2]:>9.0%}   {sum(m) / 3:>5.0%}")
    print(f"  all of them have {sum(p.numel() for p in nets[1].parameters()):,} weights")

    print("\nWho does what")
    net = nets[4]
    x, _ = cards(300, seed=1)
    with torch.no_grad():
        shares = net(x)[1]
    same = x[:, :, None, 0] == x[:, None, :, 0]
    for h in range(4):
        s = shares[:, h]
        before = s.diagonal(-1, 1, 2).mean()
        print(f"  head {'ABCD'[h]}: looks at the card before with {before:.0%}, at the beginning {s[:, 1:, 0].mean():.0%}, at the same colour {(s * same).sum(2).mean():.0%}")

    print("\nSend one home")
    print(f"  all four       {', '.join(f'{m:.0%}' for m in right(net))}")
    for h in range(4):
        print(f"  without head {'ABCD'[h]} {', '.join(f'{m:.0%}' for m in right(net, {h}))}")


if __name__ == "__main__":
    main()
