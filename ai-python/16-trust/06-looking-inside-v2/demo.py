"""Follows twelve things that are squeezed into six units, and a helper that takes them apart."""

import torch
from untangle import THINGS, Helper, Narrow, alike, own_unit, scenes, share_of, switch


def main() -> None:
    net, x = Narrow().learn(), scenes(4000, 9)
    with torch.no_grad():
        h, out = net.units(x), net.back(net.units(x))
    print("Twelve things in six units")
    there = x > 0
    print(f"  {len(THINGS)} things, {h.shape[1]} units, and {float(((out > 0.15) == there).float().mean()):.0%} of the answers are still right")

    print("\nWhat does a unit mean?")
    for u in range(3):
        print(f"  this unit calls for: {', '.join(share_of(net, u))}")
    print(f"  things with a unit of their own: {len(own_unit(h, x))} of {len(THINGS)}")

    helper = Helper(h.shape[1]).learn(net)
    with torch.no_grad():
        c = helper.calls(h)
    own = own_unit(c, x)
    print("\nA helper takes them apart")
    print(f"  {c.shape[1]} units, and {float((c > 0.05).float().sum(1).mean()):.1f} of them call at the same time on average")
    print(f"  things with a unit of their own: {len(own)} of {len(THINGS)}")
    a = alike(c, x)
    for t in ("dog", "ship", "snow"):
        i = THINGS.index(t)
        print(f"  {t}: one unit follows it by {float(a[:, i].max()):.0%}, and before it was {float(alike(h, x)[:, i].max()):.0%}")

    print("\nCalls that cost nothing")
    for price in (0.0, 0.03, 0.5):
        with torch.no_grad():
            k = Helper(h.shape[1])
        k = k.learn(net, price)
        with torch.no_grad():
            ck = k.calls(h)
            print(f"  price {price}: {float((ck > 0.05).float().sum(1).mean()):>4.1f} call at the same time, {len(own_unit(ck, x)):>2} things with a unit of their own")

    print("\nTurn one knob")
    one = torch.zeros(1, len(THINGS))
    one[0, THINGS.index("dog")] = 0.8
    for name, y in (("a picture with a dog", net.back(net.units(one))), ("the knob for the dog at zero", switch(net, helper, one, own["dog"], 0)), ("the knob for snow turned up", switch(net, helper, one, own["snow"], 1.0))):
        print(f"  {name}: {', '.join(t for t, v in zip(THINGS, y[0].tolist(), strict=True) if v > 0.2) or 'nothing'}")


if __name__ == "__main__":
    main()
