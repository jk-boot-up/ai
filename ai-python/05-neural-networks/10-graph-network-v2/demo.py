"""Follows a large school: only real friendships are stored, and the library suggests new friends."""

import torch
from friends import Attention, Average, both_ways, guess_interests, new_friends, school


def main() -> None:
    torch.set_num_threads(2)
    pairs, x, y = school()
    n = len(y)
    print("A large school")
    print(f"  {n} pupils, {pairs.shape[1]:,} friendships")
    print(f"  a full table would have {n * n:,} fields; the list has {both_ways(pairs, n).shape[1]:,} entries")

    print("\nGuess the interests")
    for loyal in (0.8, 0.6):
        marks = {"alone": [], "average of the friends": [], "friends with attention": []}
        for seed in range(3):
            pairs, x, y = school(loyal=loyal, seed=seed)
            known = torch.zeros(n, dtype=torch.bool)
            known[: 60] = True
            marks["alone"].append(guess_interests(Average, pairs, x, y, known, alone=True, seed=seed))
            marks["average of the friends"].append(guess_interests(Average, pairs, x, y, known, seed=seed))
            marks["friends with attention"].append(guess_interests(Attention, pairs, x, y, known, seed=seed))
        print(f"  {loyal:.0%} of the friends share the interest")
        for name, m in marks.items():
            print(f"    {name:<23} {sum(m) / 3:.0%} right")

    print("\nWho could become friends")
    pairs, x, y = school()
    before, after = new_friends(pairs, x)
    print(f"  a hidden friendship beats a pair of strangers in {before:.0%} of all cases before learning, and {after:.0%} after")


if __name__ == "__main__":
    main()
