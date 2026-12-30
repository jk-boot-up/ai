"""Follows wishes in words, and the pictures that come out of the noise for them."""

import torch
from wish import SECRET, Painter, all_wishes, drawn, learn, paint, recognise, text


def main() -> None:
    torch.set_num_threads(1)
    known, new, net = all_wishes(False), all_wishes(True), Painter()
    print("Pictures and their descriptions")
    print(f"  {len(known)} pictures, for example: {text(known[0])}")
    print("  never shown: " + ", ".join(f"a {c} {s}" for c, s in SECRET))

    h = learn(net)
    print("\nTell it what to draw")
    print(f"  the error falls from {h[0]:.2f} to {h[-1]:.2f}")
    wishes = ["a green cross at the top left", "a blue ring at the bottom right"]
    for a, b in zip(*map(drawn, paint(net, wishes)), strict=True):
        print(f"  {a}      {b}")

    print("\nDoes it obey")
    many = [w for w in known for _ in range(5)]
    for obey in (0.0, 1.0, 2.0):
        got = recognise(paint(net, [text(w) for w in many], obey))
        print(f"  strength {obey:.0f}: {sum(g is not None for g in got) / len(got):>4.0%} are clear pictures, {sum(g == w for g, w in zip(got, many, strict=True)) / len(got):>4.0%} show the wish")

    print("\nSomething it has never seen")
    many = [w for w in new for _ in range(10)]
    got = recognise(paint(net, [text(w) for w in many]))
    print(f"  the colour is right in {sum(bool(g) and g[0] == w[0] for g, w in zip(got, many, strict=True)) / len(got):.0%}, the place in "
          f"{sum(bool(g) and g[2] == w[2] for g, w in zip(got, many, strict=True)) / len(got):.0%}, the shape in "
          f"{sum(bool(g) and g[1] == w[1] for g, w in zip(got, many, strict=True)) / len(got):.0%}, everything in {sum(g == w for g, w in zip(got, many, strict=True)) / len(got):.0%}")
    for a, b in zip(*map(drawn, paint(net, ["a blue square at the bottom left", "a red cross at the top right"])), strict=True):
        print(f"  {a}      {b}")

    print("\nWithout a wish")
    free = [g for g in recognise(paint(net, [""] * 200)) if g]
    print(f"  {len(free)} of 200 are clear pictures, {len(set(free))} different ones")


if __name__ == "__main__":
    main()
