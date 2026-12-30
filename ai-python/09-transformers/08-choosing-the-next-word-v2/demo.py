"""Follows one and the same model while it writes coldly, warmly, and much too warmly."""

import random

import torch
from writer import NUMBER, Writer, cut, learn, mistakes, tale, write


def main() -> None:
    torch.set_num_threads(1)
    r, net = random.Random(0), Writer()
    learn(net, [tale(r) for _ in range(3000)])

    print("Always the likeliest word")
    cold = write(net, "one day", 100, warmth=0)
    print(f"  {cold[0]}")
    print(f"  100 stories, {len(set(cold))} different")

    print("\nWarmer and warmer")
    for warmth in (0.0, 0.5, 1.0, 1.5, 2.5):
        s = write(net, "one day", 200, warmth=warmth)
        print(f"  warmth {warmth}: {len(set(s)):>3} different stories of 200, {sum(not mistakes(t) for t in s) / 2:>5.1f}% without a mistake")

    print("\nMuch too warm")
    print(f"  {' '.join(write(net, 'one day', 1, 3, warmth=2.5)[0].split()[:24])} ...")

    print("\nCut off the nonsense")
    for name, how in (("everything", {}), ("only the 5 best", {"k": 5}), ("only the likely 90%", {"share": 0.9})):
        s = write(net, "one day", 200, warmth=1.5, **how)
        print(f"  {name:<20} {len(set(s)):>3} different, {sum(not mistakes(t) for t in s) / 2:>5.1f}% without a mistake")

    print("\nSure and unsure")
    with torch.no_grad():
        for start in ("one day", "one day mia went to the park . in the"):
            p = net(torch.tensor([[NUMBER[w] for w in start.split()]]))[0, -1]
            print(f"  {start} ... {int((cut(p, share=0.9) > 0).sum())} word{'s' if (cut(p, share=0.9) > 0).sum() > 1 else ''} make up 90%")


if __name__ == "__main__":
    main()
