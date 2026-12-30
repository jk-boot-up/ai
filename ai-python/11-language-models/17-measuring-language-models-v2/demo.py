"""Follows three story writers of different sizes into an exam."""

import random

import torch
from exam import Writer, average_surprise, by_kind, chance_of_luck, exam, free_writing, learn, take, tale


def main() -> None:
    torch.set_num_threads(2)
    r = random.Random(0)
    texts, new = [tale(r) for _ in range(3000)], [tale(random.Random(i)) for i in range(90_000, 90_200)]
    nets = {}
    for name, kw, steps in (("small", {"size": 16, "floors": 1, "heads": 2}, 400), ("middle", {"size": 32, "floors": 1, "heads": 4}, 270), ("big", {}, 500)):
        nets[name] = Writer(**kw)
        learn(nets[name], texts, steps)

    paper = exam(400)
    print("An exam with two choices")
    print(f"  right: {paper[0][0]}")
    print(f"  wrong: {paper[0][1]}")

    print("\nThe marks")
    got = {k: take(n, paper) for k, n in nets.items()}
    for k, n in nets.items():
        print(f"  {k:<7} {sum(p.numel() for p in n.parameters()):>7,} weights: {got[k].float().mean():.1%} right, surprise {average_surprise(n, new):.2f}")

    print("\nWhat exactly can they do")
    kinds = list(by_kind(got["big"], paper))
    print("  " + " " * 7 + "".join(f"{k:>11}" for k in kinds))
    for k in nets:
        print(f"  {k:<7}" + "".join(f"{v:>11.0%}" for v in by_kind(got[k], paper).values()))

    print("\nChoosing is easier than writing")
    for k, n in nets.items():
        print(f"  {k:<7} chooses {got[k].float().mean():>4.0%} correctly, and writes {free_writing(n):>4.0%} of its stories without a mistake")

    print("\nIs it only luck")
    for n in (20, 400):
        p = chance_of_luck(got["middle"][:n], got["big"][:n])
        print(f"  middle against big with {n:>3} questions: {got['middle'][:n].float().mean():.0%} and {got['big'][:n].float().mean():.0%}, by pure luck in {p:.1%} of the cases")


if __name__ == "__main__":
    main()
