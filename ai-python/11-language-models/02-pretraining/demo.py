"""Follows a model that has never read a word, on its way through a manual with almost eighty thousand of them."""

import math
import tempfile
from pathlib import Path

import torch
from train import Model, Training, book, pace, pieces, surprise, write


def main() -> None:
    torch.set_num_threads(2)
    text = book()
    t = pieces(text)
    ids = torch.tensor(t.encode(text).ids)
    cut = len(ids) * 9 // 10
    print("The only book")
    print(f"  {len(text.split()):,} words, {len(ids):,} pieces; the last tenth is kept secret")

    model = Model(t.get_vocab_size())
    print("\nA model that knows nothing")
    print(f"  {sum(p.numel() for p in model.parameters()):,} weights; surprise {surprise(model, ids[cut:]):.2f}, and pure guessing would be {math.log(1000):.2f}")
    print(f"  {write(model, t, 'The function', 12)}")

    steps = 700
    training = Training(model, ids[:cut], steps)
    print("\nIt reads and reads")
    for until in (50, 200, 700):
        got = training.go(until)
        print(f"  after {until:>3} steps: surprise {got:.2f} in training, {surprise(model, ids[cut:]):.2f} with the secret part")
        if until == 200:
            file = Path(tempfile.mkdtemp()) / "halfway.pt"
            training.save(file)

    print("\nHow fast")
    print("  pace at the beginning, at step 50, in the middle and at the end: " + ", ".join(f"{pace(s, steps):.5f}" for s in (0, 50, 350, 699)))

    print("\nIt writes")
    for start in ("The function", "If the class", "A list"):
        print(f"  {write(model, t, start, 30)}")

    print("\nAfter a power cut")
    a, b = (Training(Model(t.get_vocab_size(), seed=9), ids[:cut], steps) for _ in range(2))
    a.load(file)
    b.load(file)
    x, y = a.go(210), None
    b.load(file)
    y = b.go(210)
    print(f"  goes on at step 200, and comes to the same result every time: {x == y}")

    print("\nWhat a large model needs")
    print(f"  this one read {steps * 16 * 64:,} pieces; a large one reads 15,000,000,000,000, twenty million times as many")


if __name__ == "__main__":
    main()
