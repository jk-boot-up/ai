"""Follows a small language model that learns to write stories about children and animals."""

import random

import torch
from writer import WORDS, Writer, learn, mistakes, tale, write


def main() -> None:
    torch.set_num_threads(1)
    r = random.Random(0)
    texts = [tale(r) for _ in range(3000)]
    print("Three kinds of stories")
    for t in texts[:2]:
        print(f"  {t.replace(' <end>', '')}")

    net = Writer()
    print("\nThe building plan")
    print(f"  {len(WORDS)} words, {len(net.blocks)} bricks, {sum(p.numel() for p in net.parameters()):,} weights; a large model has more than a million times as many")

    print("\nIt learns")
    for steps in (60, 700):
        net = Writer()
        total = learn(net, texts, steps)
        done = [mistakes(s) for s in write(net, "one day", 100, seed=1)]
        print(f"  after {steps:>3} steps: surprise {total[-1]:.2f}, {sum(not m for m in done)} of 100 stories without a mistake")

    print("\nIt writes")
    for start, seed in (("one day", 3), ("a", 5), ("ida was", 2)):
        print(f"  {write(net, start, 1, seed)[0]}")

    print("\nWhat a strict teacher finds")
    known = {t.replace(" <end>", "") for t in texts}
    new = [s for start in ("one day", "a", "ida was", "tom was") for s in write(net, start, 100, seed=7)]
    bad = [m for s in new for m in mistakes(s)]
    print(f"  {len(new)} stories, {sum(not mistakes(s) for s in new)} without a mistake, {sum(s not in known for s in new)} were not in the book")
    for m in sorted(set(bad)):
        print(f"  {bad.count(m)} times: {m}")

    print("\nIt remembers")
    for start in ("mia was sad .", "tom was sad .", "one day lea went to the park . in the park she met a frog . the frog"):
        with torch.no_grad():
            p = net(torch.tensor([[WORDS.index(w) for w in start.split()]]))[0, -1].softmax(0).topk(1)
        print(f"  {start} ... {WORDS[p.indices[0]]} {p.values[0]:.0%}")


if __name__ == "__main__":
    main()
