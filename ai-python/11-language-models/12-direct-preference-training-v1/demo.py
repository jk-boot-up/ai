"""Follows a waiter who learns from his guests how to talk to them."""

import numpy as np
from waiter import average_kindness, chance, distance, guests, habits, kindness, learn, say, variety


def main() -> None:
    old, r = habits(), np.random.default_rng(1)
    print("A waiter with habits")
    for _ in range(4):
        s = say(old, r)
        print(f"  {s:<44} kindness {kindness(s)}")

    pairs = guests(old, 60)
    print("\nWhich was nicer")
    for good, bad in pairs[:3]:
        print(f"  liked: {good:<40} not so much: {bad}")

    new, history = learn(old, pairs)
    print("\nLearn directly from it")
    print(f"  after {len(history)} rounds, the loss has fallen from {history[0]:.2f} to {history[-1]:.2f}")
    for s in ("hello what would you like please", "what do you want now"):
        print(f"  {s}: chance {np.exp(chance(old, s)[0]):.1%} before, {np.exp(chance(new, s)[0]):.1%} after")

    print("\nHow he talks now")
    r = np.random.default_rng(1)
    for _ in range(4):
        print(f"  {say(new, r)}")
    print(f"  average kindness: {average_kindness(old):.1f} before, {average_kindness(new):.1f} after")

    print("\nThe leash")
    for leash in (0.1, 1.0, 5.0):
        t, _ = learn(old, pairs, leash, 400)
        print(f"  leash {leash:>3}: kindness {average_kindness(t):>4.1f}, {distance(t, old):.1f} away from the old habits, {variety(t):>3} different sentences")


if __name__ == "__main__":
    main()
