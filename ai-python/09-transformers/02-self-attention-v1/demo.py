"""Follows the word bank through two sentences, until it knows what it means."""

import numpy as np
from look import WORDS, alike, numbers, self_attention, simple


def main() -> None:
    print("A word with two meanings")
    a, b = "the fisher sits on the river bank", "the clerk takes my money from the bank"
    print(f"  {a}\n  {b}")
    print(f"  bank on its own: money {WORDS['bank'][0]:.0f}, water {WORDS['bank'][1]:.0f}")

    print("\nEverybody looks at everybody")
    new = {}
    for s in (a, b):
        X = numbers(s)
        Y, shares = self_attention(X, *simple())
        i = s.split().index("bank")
        new[s] = Y[i]
        print("  bank looks at " + ", ".join(f"{w} {p:.0%}" for w, p in zip(s.split(), shares[i], strict=True)))

    print("\nBank has changed")
    for s, y in new.items():
        print(f"  {'by the river' if 'river' in s else 'with money':<13} money {y[0]:.2f}, water {y[1]:.2f}")
    print(f"  the two banks are alike with {alike(*new.values()):.2f}; before, it was 1.00")

    print("\nQuestion, label, content")
    X = numbers("my clerk takes money")
    Q = np.zeros((4, 4))
    Q[3, 2] = 4.0                                       # what does something asks for people
    _, shares = self_attention(X, Q, np.eye(4), np.eye(4))
    print("  who does it? takes looks at " + ", ".join(f"{w} {p:.0%}" for w, p in zip("my clerk takes money".split(), shares[2], strict=True)))

    print("\nOnly look back")
    s = "the fisher sits on"
    _, shares = self_attention(numbers(s), *simple(), only_back=True)
    for w, row in zip(s.split(), shares, strict=True):
        print(f"  {w:<7} " + " ".join(f"{p:>4.0%}" for p in row))

    print("\nThe order does not matter")
    x = "bank river the on sits fisher the"
    Y, _ = self_attention(numbers(x), *simple())
    print(f"  bank in a mixed-up sentence is the same as before: {np.allclose(Y[0], new[a])}")


if __name__ == "__main__":
    main()
