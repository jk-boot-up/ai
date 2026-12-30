"""Follows language models of four sizes that read more and more."""

import torch
from scaling import Model, letters, rule, train, weights


def main() -> None:
    torch.set_num_threads(2)
    text, secret, kinds = letters()
    print("The same text for everybody")
    print(f"  {len(text):,} letters, {kinds} different ones; {len(secret):,} are kept secret")

    sizes, steps = (16, 64, 256), (150, 600, 2400)
    n = {s: weights(Model(kinds, s)) for s in sizes}
    print("\nSizes and reading")
    print("  surprise       " + "".join(f"{s * 256:>12,} read" for s in steps))
    loss = {}
    for s in sizes:
        loss[s] = [train(Model(kinds, s), text, secret, k) for k in steps]
        print(f"  {n[s]:>7,} weights" + "".join(f"{v:>17.2f}" for v in loss[s]))

    print("\nA rule for reading")
    a, b = rule([s * 256 for s in steps[:2]], loss[256][:2], 1.0)
    print(f"  from the first two of the largest model: surprise = 1.0 + {a:.0f} / letters^{b:.2f}")
    print(f"  for {steps[2] * 256:,} letters, the rule says {1 + a / (steps[2] * 256) ** b:.2f}, and it really is {loss[256][2]:.2f}")

    print("\nThe same amount of work")
    for s, k in ((16, 3), (64, 2), (256, 1)):
        i = k - 1
        print(f"  {n[s]:>7,} weights, {steps[i] * 256:>7,} letters: work {n[s] * steps[i] * 256 / 1e9:>5.1f} billion, surprise {loss[s][i]:.2f}")

    print("\nWhat people do with it")
    print("  a rule of thumb: twenty pieces of text for each weight")
    for name, w in (("this one", n[256]), ("a small one", 1e9), ("a large one", 70e9)):
        print(f"  {name:<12} {w:>14,.0f} weights -> {20 * w:>18,.0f} pieces")


if __name__ == "__main__":
    main()
