"""Follows a network that learns about animals only by filling gaps in sentences."""

import random

import torch
from missing import ANIMALS, NUMBER, Encoder, fill, learn, right, sentence, table


def shown(guesses: list[tuple[str, float]]) -> str:
    return ", ".join(f"{w} {p:.0%}" for w, p in guesses)


def main() -> None:
    torch.set_num_threads(1)
    r = random.Random(2)
    print("Sentences with gaps")
    for _ in range(3):
        s = sentence(r)
        i = r.randrange(1, len(s))
        print(f"  {' '.join('___' if k == i else w for k, w in enumerate(s))}   ({s[i]})")

    both, back = Encoder(), Encoder(only_back=True)
    print("\nIt fills gaps")
    print(f"  before: the ___ eats bones -> {shown(fill(both, 'the ___ eats bones in the house'))}")
    h = learn(both)
    print(f"  after:  the ___ eats bones -> {shown(fill(both, 'the ___ eats bones in the house', 2))}")
    print(f"  surprise {h[0]:.2f} -> {h[-1]:.2f}")

    print("\nWhat it has found out")
    for t in ("the cow eats ___ in the barn", "the bird often ___ softly in the garden", "it always eats cheese and ___ very softly"):
        print(f"  {t} -> {shown(fill(both, t, 1))}")

    print("\nLook in both directions")
    learn(back)
    print("                     animal    food   sound")
    for name, net in (("in both directions", both), ("only to the left", back)):
        print(f"  {name:<18} {right(net, 0):>6.0%}  {right(net, 1):>6.0%}  {right(net, 2):>6.0%}")

    print("\nSometimes nobody can know")
    print(f"  the cat eats milk in the ___ -> {shown(fill(both, 'the cat eats milk in the ___'))}")

    print("\nThe same word, two meanings")
    with torch.no_grad():
        one, two = (torch.stack([both.meaning(table([f"it always eats {f} and {s} very {how}".split()]))[0, 0] for f, s in ANIMALS.values()]) for how in ("softly", "loudly"))
    far = torch.cdist(one, two)
    same = far.diagonal().mean()
    print(f"  the word it always goes in as the same {len(both.words.weight[NUMBER['it']])} numbers, and comes out different")
    print(f"  distance if the same animal is meant {same:.1f}, if another one is meant {(far.sum() - far.diagonal().sum()) / 30:.1f}")
    print(f"  so it finds the same animal in another sentence: {int((far.argmin(1) == torch.arange(6)).sum())} of 6")


if __name__ == "__main__":
    main()
