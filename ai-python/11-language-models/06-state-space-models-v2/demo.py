"""Follows two readers with a diary full of small talk: one notes everything, and the other one chooses."""

import torch
from notes import Reader, diary, learn, right, size_of_notes


def main() -> None:
    torch.set_num_threads(2)
    x, y = diary(1, 24)
    print("A diary full of small talk")
    print(f"  {' '.join('BELL' if v == 16 else str(v) for v in x[0].tolist())}")
    print(f"  what follows the bell is important: {y[0].tolist()}")

    print("\nNote everything, or choose")
    nets = {}
    for name, choosy in (("notes everything", False), ("chooses", True)):
        m = nets[name] = Reader(choosy)
        learn(m)
        print(f"  {name:<17} {right(m, 24):.0%} right")

    m = nets["chooses"]
    print("\nLonger than in training")
    for n in (24, 48, 96, 400):
        print(f"  {n:>3} words: chooses {right(m, n):.0%}, notes everything {right(nets['notes everything'], n):.0%}")

    print("\nThe size of the note")
    with torch.no_grad():
        for n in (24, 400):
            _, state = m(diary(1, n)[0])
            print(f"  after {n:>3} words: {size_of_notes(state)} numbers; a transformer of this size would keep {n * 2 * 2 * 64:,}")

    print("\nRead in two parts")
    with torch.no_grad():
        z, _ = diary(5, 40, seed=3)
        whole, _ = m(z)
        _, state = m(z[:, :17])
        rest, _ = m(z[:, 17:], state)
    print(f"  the first part, a break, and then the rest: the same answer {torch.allclose(whole, rest, atol=1e-4)}")


if __name__ == "__main__":
    main()
