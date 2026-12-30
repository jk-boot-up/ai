"""Follows random points on their way to becoming digits, first with detours, and then nearly straight."""

import torch
from straight import Judge, Painter, again, detour, digits, learn, noise, seen, side_by_side, walk


def main() -> None:
    torch.set_num_threads(1)
    x, y, _, _ = digits()
    judge, net, z = Judge(x, y), Painter(), noise(1000)
    print("Only the direction")
    h = learn(net, x)
    print(f"  the error falls from {h[0]:.2f} to {h[-1]:.2f}; it stays above zero, for many lines cross at each place")

    print("\nOn the way")
    way = walk(net, z, 30)
    print(side_by_side(*(seen(way[k][1]) for k in (0, 12, 21, 30))))

    print("\nHow many steps")
    for steps in (1, 2, 5, 10, 30):
        clear, kinds = judge.report(seen(walk(net, z, steps)[-1]))
        print(f"  {steps:>2} step{'s' if steps > 1 else ' '}: {clear:>4.0%} clear, {kinds:>2} different digits")
    print(f"  the way is {detour(way):.2f} times as long as a straight line")

    print("\nMake the way straight")
    fast = again(net)
    print(f"  learned again from its own ways: {detour(walk(fast, z, 30)):.2f} times as long")
    for steps in (1, 2, 5):
        clear, kinds = judge.report(seen(walk(fast, z, steps)[-1]))
        print(f"  {steps:>2} step{'s' if steps > 1 else ' '}: {clear:>4.0%} clear, {kinds:>2} different digits")

    print("\nThere and back")
    back = [walk(net, z[:200], 100)[-1]]
    with torch.no_grad():
        for i in range(100, 0, -1):
            back.append(back[-1] - net(back[-1], torch.full((200,), i / 100)) / 100)
    print(f"  from the digit back to the noise, the start is found again with {torch.nn.functional.cosine_similarity(back[-1], z[:200]).mean():.0%} likeness")


if __name__ == "__main__":
    main()
