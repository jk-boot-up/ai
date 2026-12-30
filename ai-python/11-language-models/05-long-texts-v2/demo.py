"""Follows a reader who has practised with short texts, and suddenly gets a long one."""

import torch
from book import Reader, learn, register, right


def main() -> None:
    torch.set_num_threads(2)
    x, y = register(1, 6, 6)
    names = {60: "...", 61: "?"}
    print("Find it again")
    print(f"  {' '.join(names.get(v, f'name{v}' if v < 40 else f'thing{v - 40}') for v in x[0, :-10].tolist())} -> thing{y[0, 0]}")

    m = Reader()
    learn(m, 400, (32,), 0.006)
    print("\nLonger and longer")
    for n in (32, 64, 128, 256, 512):
        print(f"  {n:>3} words: {right(m, n):>4.0%} right")

    print("\nSqueeze the places")
    for n in (128, 512):
        m.stretch = n / 32
        a = right(m, n)
        m.stretch = 1.0
        print(f"  {n} words, squeezed to the places of 32: {a:.0%} in place of {right(m, n):.0%}")

    print("\nPractise a little with long texts")
    learn(m, 60, (32, 128, 256), rate=0.001, start=5000)
    for n in (32, 128, 256, 512):
        print(f"  {n:>3} words: {right(m, n):>4.0%} right")

    print("\nOnly look at the neighbours")
    for w in (256, 64):
        m.window = w
        print(f"  windows of {w:>3}, a text of 256 words: {right(m, 256):.0%} right")


if __name__ == "__main__":
    main()
