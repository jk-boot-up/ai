"""Follows a big writer and a small helper through sixty stories."""

import random

import torch
from guess import NUMBER, WORDS, Counter, Writer, alone, copied, learn, mistakes, tale, together


def main() -> None:
    torch.set_num_threads(2)
    r = random.Random(0)
    texts = [tale(r) for _ in range(3000)]
    big, small = Writer(), Writer(24, 1, 2)
    learn(big, texts, 600)
    learn(small, texts, 400)
    size = [sum(p.numel() for p in n.parameters()) for n in (big, small)]
    print("Two writers")
    print(f"  the master has {size[0]:,} weights, the helper {size[1]:,}: {size[0] / size[1]:.0f} times fewer")

    starts = [[NUMBER[tale(r).split()[0]]] for _ in range(60)]
    m, h = Counter(big), Counter(small)
    print("\nThe master alone")
    g = torch.Generator().manual_seed(1)
    a = [alone(m, s, g) for s in starts]
    words = sum(len(x) - 1 for x in a)
    good = sum(not mistakes(" ".join(WORDS[i] for i in x[:-1])) for x in a) / 60
    print(f"  60 stories, {words:,} words, {m.calls:,} calls; {good:.0%} without a mistake")

    print("\nTogether")
    m.calls, h.calls = 0, 0
    b = [together(m, h, s, g) for s in starts]
    words = sum(len(x) - 1 for x, _, _ in b)
    good = sum(not mistakes(" ".join(WORDS[i] for i in x[:-1])) for x, _, _ in b) / 60
    tried, counted = sum(t for _, t, _ in b), sum(c for _, _, c in b)
    print(f"  60 stories, {words:,} words, {m.calls:,} calls of the master: {words / m.calls:.1f} words for each; {good:.0%} without a mistake")
    print(f"  {counted / tried:.0%} of the guesses counted")
    print(f"  {' '.join(WORDS[i] for i in b[3][0][:-1])}")

    print("\nAlways the likeliest word")
    same = [alone(m, s, g, 0) == together(m, h, s, g, 0)[0] for s in starts[:20]]
    print(f"  with and without the helper, exactly the same story: {sum(same)} of {len(same)}")

    print("\nA helper without a network")
    m.calls = 0
    c = [copied(m, s) for s in starts]
    words = sum(len(x) - 1 for x, _ in c)
    print(f"  he guesses that the story repeats itself: {words / m.calls:.2f} words for each call, and he costs nothing")
    print(f"  the same story as the master alone: {all(x == alone(m, s, g, 0) for (x, _), s in zip(c, starts, strict=True))}")


if __name__ == "__main__":
    main()
