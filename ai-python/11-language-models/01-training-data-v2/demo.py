"""Follows three thousand web pages through the washing line."""

import numpy as np
from clean import nose, pile, prints, text_of, twins, without_twins


def main() -> None:
    pages, good, source = pile(3000)
    texts = [text_of(p) for p in pages]
    print("A larger pile")
    print(f"  {len(pages):,} pages, {good.mean():.0%} of them good, {(source >= 0).mean():.0%} copied from another one")
    for i in (int(np.flatnonzero(good)[0]), int(np.flatnonzero(~good)[0])):
        print(f"  {texts[i][:86]} ...")

    print("\nA nose for good texts")
    n = nose(texts[:200], good[:200])
    smell = n.predict(texts[200:])
    print(f"  people have judged 200 pages; for the other {len(texts) - 200:,}, the nose is right in {(smell == good[200:]).mean():.1%}")

    print("\nFind the twins")
    marks = prints(texts)
    pairs, looked = twins(marks)
    everybody = len(texts) * (len(texts) - 1) // 2
    print(f"  everybody with everybody would be {everybody:,} comparisons; with drawers, it was {looked:,}")
    keep = without_twins(len(texts), pairs)
    print(f"  thrown away: {(~keep).sum()}; copies found {(~keep & (source >= 0)).sum() / (source >= 0).sum():.0%}, honest pages lost {(~keep & (source < 0)).sum()}")

    print("\nThe fingerprint")
    j = int(np.flatnonzero(source >= 0)[1])
    print(f"  page {j} and its original {source[j]}: {(marks[j] == marks[source[j]]).mean():.0%} of the 64 numbers are the same; with another page {(marks[j] == marks[1]).mean():.0%}")

    print("\nWhat is left")
    left = keep & n.predict(texts)
    print(f"  {left.sum():,} of {len(texts):,} pages, {good[left].mean():.1%} of them good")
    words = sum(len(t.split()) for t, k in zip(texts, left, strict=True) if k)
    print(f"  {words:,} words; a large model reads more than ten million times as many")


if __name__ == "__main__":
    main()
