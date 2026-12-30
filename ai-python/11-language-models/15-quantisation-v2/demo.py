"""Follows a small writer that has to get by with less and less memory."""

import random

import torch
from small import Writer, good, learn, practise, room, shrink, surprise, tale


def main() -> None:
    torch.set_num_threads(2)
    r = random.Random(0)
    texts, new = [tale(r) for _ in range(3000)], [tale(random.Random(i)) for i in range(90_000, 90_100)]
    net = Writer()
    learn(net, texts, 600)
    print("With all the decimal places")
    print(f"  32 bits: {room(net):>8,} bytes, surprise {surprise(net, new):.3f}, {good(net):.0%} of the stories are good")

    print("\nFewer and fewer rungs")
    for bits in (8, 4, 3, 2):
        s = shrink(net, bits)
        much = f"{room(s):>8,} bytes" if bits in (8, 4) else "stored like 4 bits"
        print(f"  {bits:>2} bits: {much}: surprise {surprise(s, new):.3f}, {good(s):.0%} of the stories are good")

    print("\nLarge and small groups")
    for group in (64, 32, 8):
        s = shrink(net, 3, group)
        print(f"  3 bits, groups of {group:>2}: surprise {surprise(s, new):.3f}")

    print("\nPractise on the ladder")
    p = shrink(practise(net, texts, 2), 2)
    print(f"  2 bits after some practice: surprise {surprise(p, new):.3f}, {good(p):.0%} of the stories are good")

    print("\nWhat fits into 8 GB")
    for name, many in (("1 billion weights", 1), ("8 billion weights", 8), ("70 billion weights", 70)):
        fits = [f"{b} bits {many * b / 8:.1f} GB {'fits' if many * b / 8 < 5.5 else 'does not fit'}" for b in (16, 4)]
        print(f"  {name:<19} " + ", ".join(fits))


if __name__ == "__main__":
    main()
