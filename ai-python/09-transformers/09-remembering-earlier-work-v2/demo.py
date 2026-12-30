"""Follows several texts that are written at the same time, and the notebook that goes with them."""

import torch
from memory import Model, megabytes, write


def main() -> None:
    torch.set_num_threads(1)
    m = Model()
    x = torch.randint(100, (4, 20), generator=torch.Generator().manual_seed(0))
    print("Four texts at once")
    slow, a = write(m, x, 200, remember=False)
    fast, b = write(m, x, 200)
    print(f"  20 words are given and 200 written; the same texts: {torch.equal(slow, fast)}")
    print(f"  more than twice as fast with notes: {a > 2 * b}")

    print("\nA notebook with room")
    notes = m.notebooks(4)
    with torch.no_grad():
        m(x, notes)
        print(f"  after reading: {notes[0].n} of {m.longest} pages are full; size {tuple(notes[0].k.shape)}")
        m(x[:, :1], notes)
    print(f"  one word more: {notes[0].n} pages, and nothing had to be copied")

    print("\nThe notes of a large model")
    print("  32 bricks, 32 heads with 128 numbers each, two bytes for each number")
    for words in (1000, 8000, 128_000):
        print(f"  {words:>7,} words: {megabytes(32, 32, 128, words):>8,.0f} MB for one reader, {megabytes(32, 32, 128, words, 50):>9,.0f} MB for fifty")

    print("\nShare the notes")
    for shared in (32, 8, 1):
        print(f"  {shared:>2} of 32 heads take notes: {megabytes(32, shared, 128, 8000):>5,.0f} MB for 8,000 words")
    few = Model(shared=2)
    print(f"  our model with 2 in place of 8: {sum(p.numel() for p in m.parameters()):,} -> {sum(p.numel() for p in few.parameters()):,} weights, notes {m.notebooks(1)[0].k.numel():,} -> {few.notebooks(1)[0].k.numel():,}")
    print(f"  and it still writes the same with and without notes: {torch.equal(write(few, x, 50, False)[0], write(few, x, 50)[0])}")

    print("\nThe same beginning")
    print("  a hundred users, each with the same 2,000 words of instructions and 100 words of their own")
    print(f"  everything anew: {100 * 2100:,} words to read; with shared notes for the beginning: {2000 + 100 * 100:,}")


if __name__ == "__main__":
    main()
