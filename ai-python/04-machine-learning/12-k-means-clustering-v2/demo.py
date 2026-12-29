"""Follows a printer who only has a few pots of paint, and a shop that wants to know its customers."""

import numpy as np
from kmeans import bytes_needed, customers, fewer_colours, groups, judge, picture


def main() -> None:
    image = picture()
    different = len(np.unique(image.reshape(-1, 3), axis=0))
    print("A photo with too many colours")
    print(f"  {image.shape[0]} rows, {image.shape[1]} columns, {different:,} different colours, {bytes_needed(image):,} bytes")

    print("\nA few pots of paint")
    for colours in (2, 4, 16, 64):
        painted, _ = fewer_colours(image, colours)
        print(f"  {colours:>2} colours: {np.abs(painted - image).mean() * 255:>4.1f} of 255 wrong on average, {bytes_needed(image, colours):>6,} bytes")

    X = customers()
    print("\nThe customers of a shop")
    print(f"  {len(X)} customers; the first: {X[0, 0]:.1f} visits a month, {X[0, 1]:.1f} for each visit")

    print("\nHow many groups")
    for k in range(2, 7):
        print(f"  {k} groups: silhouette {judge(X, k):.2f}")

    print("\nThe groups")
    centres, member = groups(X, 3)
    for k, (visits, money) in enumerate(centres):
        print(f"  {np.sum(member == k)} customers: {visits:.1f} visits a month, {money:.0f} for each visit, {visits * money:.0f} a month")

    print("\nGroups where there are none")
    nothing = np.random.default_rng(0).random((300, 2))
    print(f"  300 random points still give 3 groups of {np.bincount(groups(nothing, 3)[1]).tolist()}, silhouette {judge(nothing, 3):.2f}")


if __name__ == "__main__":
    main()
