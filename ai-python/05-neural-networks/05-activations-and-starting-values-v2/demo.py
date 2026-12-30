"""Follows a mechanic who hangs an ear on every layer of a deep network, to hear where the signal is lost."""

import torch
from signals import asleep, blame, deep, learn, listen, rings


def short(v: float) -> str:
    return "gone" if v < 1e-6 else "exploded" if v > 1e6 else f"{v:.2g}"


def main() -> None:
    torch.set_num_threads(2)
    X, y = rings()
    net = deep("relu")
    print("A deep network")
    print(f"  {len(list(net)) // 2} hidden layers, {sum(p.numel() for p in net.parameters()):,} weights")

    print("\nAn ear on every layer")
    for start in ("small", "good", "large"):
        heard = listen(deep("relu", start), X)
        print(f"  {start:<6} start: {short(heard[0])} after one layer, {short(heard[5])} in the middle, {short(heard[-1])} at the end")

    print("\nWhere the blame arrives")
    for bend in ("sigmoid", "tanh", "relu", "gelu"):
        b = blame(deep(bend), X, y)
        print(f"  {bend:<8} first layer {short(b[0])}, last layer {short(b[-1])}")

    print("\nWho learns")
    for bend, start in (("sigmoid", "good"), ("tanh", "good"), ("relu", "small"), ("relu", "good"), ("gelu", "good")):
        h = learn(deep(bend, start), X, y)
        print(f"  {bend:<8} {start:<6} surprise {h[0]:.2f} at the start, {h[-1]:.2f} after 200 rounds")

    print("\nNeurons that are asleep")
    for rate in (0.05, 1.0):
        net = deep("relu", depth=4)
        before = asleep(net, X)
        h = learn(net, X, y, 100, rate)
        print(f"  steps of {rate:<4}: {before:.0%} asleep before, {asleep(net, X):.0%} after; surprise {h[-1]:.2f}")


if __name__ == "__main__":
    main()
