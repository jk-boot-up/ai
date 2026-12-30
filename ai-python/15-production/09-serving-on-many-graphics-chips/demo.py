"""Follows a very big model that fits into no single chip, and a thousand people who want to talk to it."""

import numpy as np
from hall import BIG, CENTRE, GB, LAPTOP, SMALL, chips_for_one_copy, copies, desks, fits, split, visitors_for_one_copy, words_a_second

WORDS = 8000


def main() -> None:
    print("It does not fit")
    for m in (SMALL, BIG):
        print(f"  {m.name}: {m.weights / 1e9:,.1f} billion weights, {m.size / GB:,.0f} GB")
        for c in (LAPTOP, CENTRE):
            print(f"    {c.name}, {c.room / GB:.0f} GB: {'fits' if fits(m, c) else 'does not fit'}")

    n = chips_for_one_copy(BIG, CENTRE)
    print("\nShare every table")
    print(f"  the very big model needs {n} chips together, each has {BIG.size / n / GB:.0f} GB of it")
    rng = np.random.default_rng(0)
    w, x = rng.normal(size=(512, 256)), rng.normal(size=256)
    y, parts = split(w, x, n)
    print(f"  a small table of 512 by 256, shared among {n}: {parts[0]:,} numbers each")
    print(f"  the same result as on one chip: {'yes' if np.allclose(y, w @ x) else 'no'}")

    print("\nRoom for conversations")
    print(f"  a conversation with {WORDS:,} words takes {BIG.memory(WORDS) / GB:.1f} GB")
    v = visitors_for_one_copy(BIG, CENTRE, n, WORDS)
    print(f"  so {v} visitors fit into one copy at the same time")

    k, chips = copies(BIG, CENTRE, 1000, WORDS)
    print("\nA thousand visitors")
    print(f"  {k} copies with {n} chips each: {chips} chips")
    print(f"  {chips * CENTRE.watts / 1000:.0f} kilowatts for the chips alone")
    print(f"  with short conversations of 2,000 words: {copies(BIG, CENTRE, 1000, 2000)[1]} chips")

    print("\nWhy more chips are faster")
    for c in (4, 8, 16):
        print(f"  {c:>2} chips together: at most {words_a_second(BIG, CENTRE, c):.0f} words a second for one visitor")

    rules = "you are the friendly assistant of our shop " * 25
    people = [f"{rules}customer {c} says hello|and this is question number {i}" for i, c in enumerate(rng.integers(0, 40, 400))]
    print("\nThe right desk")
    a, b = desks(people, k, False), desks(people, k, True)
    print(f"  {len(people)} questions from 40 people, {k} desks")
    print(f"  simply the next desk: {a:,} words to read")
    print(f"  the desk that knows you: {b:,} words to read")


if __name__ == "__main__":
    main()
