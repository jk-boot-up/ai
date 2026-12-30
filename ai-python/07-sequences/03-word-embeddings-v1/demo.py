"""Follows a stranger who does not know any word, and finds out from the neighbours which ones belong together."""

import numpy as np
from words import ANIMALS, FOODS, TOWNS, Words, texts


def main() -> None:
    sentences = texts()
    w = Words(sentences)
    print("Many simple sentences")
    print(f"  {len(sentences):,} sentences, {len(w.words)} different words, for example: {' '.join(sentences[0])}")

    print("\nWho are the neighbours")
    for word in ("dog", "cat", "bread"):
        row = w.counts[w.place[word]]
        print(f"  {word:<6} " + ", ".join(f"{w.words[i]} {row[i]:.0f}" for i in np.argsort(-row, kind="stable")[:5]))

    print("\nOften or surprising")
    for a, b in (("dog", "the"), ("dog", "feed"), ("dog", "salt")):
        i, j = w.place[a], w.place[b]
        print(f"  {a} and {b:<5} met {w.counts[i, j]:>4.0f} times, surprising: {w.surprise[i, j]:.2f}")

    print("\nA few numbers for each word")
    print(f"  {len(w.words)} counts become {w.points.shape[1]} numbers")
    for a, b in (("dog", "cat"), ("dog", "bread"), ("paris", "rome")):
        print(f"  {a} and {b}: {w.alike(a, b):.2f}")
    for word in ("dog", "pizza", "london"):
        print(f"  closest to {word}: {', '.join(x for x, _ in w.nearest(w[word], 4, (word,)))}")
    groups = (ANIMALS, FOODS, TOWNS)
    inside = np.mean([w.alike(a, b) for g in groups for a in g for b in g if a != b])
    outside = np.mean([w.alike(a, b) for g in groups for h in groups if g is not h for a in g for b in h])
    print(f"  within a group {inside:.2f}, between groups {outside:.2f}")

    print("\nCalculating with words")
    for a, b, c in (("man", "woman", "king"), ("king", "man", "queen"), ("man", "woman", "boy")):
        print(f"  {a} is to {b} as {c} is to {w.is_to(a, b, c)[0][0]}")


if __name__ == "__main__":
    main()
