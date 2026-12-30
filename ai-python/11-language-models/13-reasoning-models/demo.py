"""Follows a small model that is asked for the last digit of a sum, and discovers thinking."""

import random

import torch
from think import Model, answer, question, read, reward, right, show, vote, written


def main() -> None:
    torch.set_num_threads(2)
    q = question(random.Random(4))
    print("Off the top of your head, or with notes")
    print(f"  at once:    {show(written(q, False))}")
    print(f"  with notes: {show(written(q, True))}")

    print("\nTwo pupils")
    for name, share in (("answers at once", 0.0), ("makes notes", 1.0)):
        m = Model()
        read(m, share, 400)
        print(f"  {name:<16} {right(m)[0]:>4.0%} right after the same number of exercises")

    print("\nA pupil with mixed habits")
    m = Model(seed=1)
    read(m, 0.4, 900, slip=0.15)
    good, thinks = right(m)
    print(f"  {good:.0%} right; it makes notes in {thinks:.0%} of the cases")

    print("\nOnly the result is rewarded")
    new, history = reward(m, 45)
    for a in (0, 15, 30):
        part = history[a : a + 15]
        print(f"  rounds {a:>2} to {a + 14}: {sum(h[0] for h in part) / 15:>4.0%} right, {sum(h[1] for h in part) / 15:>4.0%} with notes")
    good, thinks = right(new)
    print(f"  afterwards: {good:.0%} right, with notes in {thinks:.0%} of the cases")
    print(f"  {show(answer(new, [q], 1)[0].tolist())}")

    print("\nAsk several times")
    print("  before the rewards: " + ", ".join(f"{times} answers for each question {vote(m, times, 200):.0%} right" for times in (1, 5, 25)))


if __name__ == "__main__":
    main()
