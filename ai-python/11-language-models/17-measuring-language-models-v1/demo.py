"""Follows a few models into an exam, and an examiner who is learning, too."""

import numpy as np
from exam import answers, arena, exact, fair, ladder, overlap, really_better, span, without_luck


def main() -> None:
    print("What counts as right")
    said = ["Paris", "It is Paris.", "paris", "The answer is: Paris!", "Lyon"]
    print(f"  letter by letter: {sum(exact(a, 'Paris') for a in said)} of 5 right, after tidying up: {sum(fair(a, ['Paris']) for a in said)} of 5")
    print(f"  a long answer: {overlap('The dog chased the red ball.', 'A dog chased a ball'):.0%} of the words fit")

    print("\nLuck")
    for share in (0.25, 0.4, 0.85):
        print(f"  {share:.0%} right with four choices each: {without_luck(share, 4):.0%} without luck")

    print("\nHow sure are we")
    for n in (20, 200, 2000):
        a, b = span(round(n * 0.8), n)
        print(f"  80% of {n:>5,} questions: the real ability lies between {a:.0%} and {b:.0%}")

    print("\nIs the new one better")
    r = np.random.default_rng(1)
    for n in (50, 1000):
        d = r.normal(0, 1.5, n)
        a, b = answers(1.0, d, 2), answers(1.3, d, 3)
        print(f"  {n:>5,} questions: old {a.mean():.1%}, new {b.mean():.1%}; the new one would win in {really_better(a, b):.0%} of all exams")

    print("\nThe exam was in the textbook")
    d = r.normal(0, 1.5, 1000)
    known = r.random(1000) < 0.4
    fresh = r.normal(0, 1.5, 1000)
    print(f"  honest:  {answers(1.0, d, 5).mean():.0%} in the known exam, {answers(1.0, fresh, 6).mean():.0%} in a new one")
    print(f"  cheater: {answers(0.0, d, 7, known).mean():.0%} in the known exam, {answers(0.0, fresh, 8).mean():.0%} in a new one")

    print("\nPeople compare")
    real = {"big": 1120.0, "middle": 1000.0, "small": 880.0}
    for n in (30, 3000):
        print(f"  after {n:>5,} comparisons: " + ", ".join(f"{k} {v:.0f}" for k, v in sorted(ladder(arena(real, n)).items(), key=lambda t: -t[1])))
    print("  really:                  " + ", ".join(f"{k} {v:.0f}" for k, v in real.items()))

    print("\nA judge with a soft spot")
    same = {"A": 1000.0, "B": 1000.0}
    r = np.random.default_rng(4)
    always = np.mean([r.random() < 1 / (1 + 10 ** (-150 / 400)) for _ in range(2000)])
    print(f"  two equally good models: if A always comes first, A wins {always:.0%}")
    games = arena(same, 8000, 150)
    print(f"  if the order is decided by dice, A wins {np.mean([w == 'A' for w, _ in games]):.0%}")


if __name__ == "__main__":
    main()
