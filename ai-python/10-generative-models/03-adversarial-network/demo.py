"""Follows a forger who has never seen a real digit, and an expert who gives nothing away but a yes or no."""

import torch
from forger import Judge, digits, duel, expert, forger, paint, side_by_side


def main() -> None:
    torch.set_num_threads(1)
    x, y, _, _ = digits()
    judge, f, e = Judge(x, y), forger(), expert()
    print("The first forgery")
    print(side_by_side(*paint(f, 3)))

    print("\nThe duel")
    for i, right, clear, kinds in duel(f, e, x, judge=judge):
        print(f"  after {i:>5,} rounds: the expert is right in {right:.0%}, {clear:>4.0%} of the forgeries are clear digits, {kinds:>2} different ones")

    print("\nThe best forgeries")
    z = paint(f, 200, 5)
    clear, which = judge.sees(z)
    print(side_by_side(*z[clear][:4]))
    print(f"  the judge takes them for {', '.join(str(d) for d in which[clear][:4].tolist())}; copies from the book: {int((torch.cdist(z, x).min(1).values < 0.3).sum())} of 200")

    print("\nIf one of them is too strong")
    for name, fr, er in (("the expert learns ten times as fast", 0.0004, 0.004), ("the forger learns ten times as fast", 0.004, 0.0004)):
        g, d = forger(), expert()
        _, right, clear, kinds = duel(g, d, x, 1500, fr, er, 1500, judge)[-1]
        print(f"  {name}: expert right in {right:.0%}, {clear:.0%} clear, {kinds} different ones")


if __name__ == "__main__":
    main()
