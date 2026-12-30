"""Follows two translators. One reads the sentence once and must remember it, and the other may look back."""

import torch
from looking_back import Translator, learn, pairs, right


def main() -> None:
    torch.set_num_threads(1)
    data = pairs(3000, (0, 1, 2, 3), 0)
    print("Sentences for the translators")
    for a, b in data[:2]:
        print(f"  {' '.join(a)}\n    -> {' '.join(b)}")

    print("\nRemember, or look back")
    nets = {}
    for look in (False, True):
        net = nets[look] = Translator(look)
        h = learn(net, data)
        print(f"  {'may look back' if look else 'one thought':<14} surprise {h[0]:.2f} -> {h[-1]:.3f}")

    print("\nThe longer the sentence")
    print("  words        " + "".join(f"{6 + 2 * k:>6}" for k in range(4)))
    for look in (False, True):
        marks = [right(nets[look], pairs(200, (k,), 10 + k)) for k in range(4)]
        print(f"  {'may look back' if look else 'one thought':<13}" + "".join(f"{m:>6.0%}" for m in marks))

    print("\nWhere does it look")
    s = "the old man buys the red hat today".split()
    said, looks = nets[True].translate([s])
    for i, w in enumerate(said[0]):
        best = int(looks[0, i].argmax())
        print(f"  writes {w:<7} looks at {s[best]:<6} {looks[0, i, best]:.0%}")


if __name__ == "__main__":
    main()
