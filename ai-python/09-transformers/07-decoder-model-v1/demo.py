"""Follows a tiny model that has read a few hundred short stories, and then writes its own."""

import random

import numpy as np
from writer import NAMES, NUMBER, WORDS, Writer, learn, makes_sense, tale, write


def main() -> None:
    r = random.Random(0)
    texts = [tale(r) for _ in range(400)]
    print("A book of short stories")
    print(f"  {texts[0].replace(' <end>', '')}")
    print(f"  {len(texts)} stories, {len(WORDS)} different words")

    w = Writer()
    print("\nBefore the training")
    print(f"  {sum(v.size for v in w.all().values()):,} weights, all of them by chance")
    print(f"  {' '.join(write(w, 'mia', random.Random(1)).split()[:12])} ...")

    print("\nAlways guess the next word")
    h = learn(w, texts)
    for i in (1, 50, 100, 300):
        print(f"  after {i:>3} steps: surprise {h[i - 1]:.2f}")

    print("\nIt writes")
    q = random.Random(4)
    for n in ("mia", "ben"):
        print(f"  {write(w, n, q)}")

    print("\nDoes it make sense")
    q = random.Random(5)
    new = [write(w, q.choice(NAMES), q) for _ in range(100)]
    known = {t.replace(" <end>", "") for t in texts}
    print(f"  {sum(map(makes_sense, new))} of 100 stories make sense, and {sum(s not in known for s in new)} of 100 were not in the book")

    print("\nHow sure is it")
    for start in ("tom had a", "tom had a blue boat . one day tom lost the", "tom had a blue boat . one day tom"):
        p = w.forward(np.array([[NUMBER[t] for t in start.split()]]))[0][0, -1]
        p = np.exp(p - p.max())
        p /= p.sum()
        best = p.argsort()[::-1][:3]
        print(f"  {start} ... " + ", ".join(f"{WORDS[i]} {p[i]:.0%}" for i in best))


if __name__ == "__main__":
    main()
