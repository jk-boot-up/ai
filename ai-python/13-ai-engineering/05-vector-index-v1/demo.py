"""Follows one question to a million places, and into eight drawers."""

from drawers import Drawers, compare, look_at_all, many


def main() -> None:
    x, questions = many(1_000_000), many(100, seed=1)
    truth = [look_at_all(x, q) for q in questions]
    print("A million places")
    print(f"  {len(x):,} places with {x.shape[1]} numbers each, {x.nbytes / 1e6:.0f} MB")
    print(f"  looking at all of them takes {x.size:,} multiplications for a single question")

    index = Drawers(x)
    sizes = index.sizes()
    print("\nSorted into drawers")
    print(f"  {len(sizes):,} drawers, with {sizes.mean():,.0f} places each on average")
    print(f"  the emptiest has {sizes.min():,}, and the fullest {sizes.max():,}")

    print("\nOpen only the nearest")
    got, looked = index.search(questions[0], 8)
    print(f"  8 drawers opened: {looked:,} places looked at, in place of {len(x):,}")
    print(f"  {len(set(got.tolist()) & set(truth[0].tolist()))} of the 10 true neighbours found")

    print("\nHow many drawers")
    print("  opened   found   looked at")
    for n in (1, 4, 16, 64):
        found, share = compare(index, questions, truth, n)
        print(f"  {n:>6}   {found:>5.0%}   {share:>9.1%}")

    print("\nSomething new arrives")
    new, ask = many(100_000, 50, seed=2, world=7), many(100, 50, seed=3, world=7)
    index.add(new)
    after = [look_at_all(index.x, q) for q in ask]
    found, share = compare(index, ask, after, 4)
    print(f"  {len(new):,} new places, all of a kind that nobody has seen before")
    print(f"  the fullest drawer now has {index.sizes().max():,}")
    print(f"  4 drawers opened: {found:.0%} found, {share:.1%} looked at")


if __name__ == "__main__":
    main()
