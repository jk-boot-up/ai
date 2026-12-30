"""Follows words that begin at random places and move until they lie next to their friends."""

import torch
from words import Points, texts


def main() -> None:
    torch.set_num_threads(1)
    sentences = texts()
    p = Points(sentences)
    print("A table to look things up")
    print(f"  {len(p.words)} words, {p.word.embedding_dim} numbers each: a table with {p.word.weight.numel():,} weights")
    i = p.place["dog"]
    same = torch.equal(p.word(torch.tensor(i)), nn_one_hot(i, len(p.words)) @ p.word.weight)
    print(f"  taking row {i} is the same as multiplying with a table of zeros and a single one: {same}")

    print("\nGuess the neighbours")
    print(f"  {len(p.meetings(sentences)):,} meetings of two words; example: {' '.join(sentences[0])}")
    print(f"  before learning: {p.tidy():.0%} of the nearest words are from the same group")
    print(f"  closest to dog: {', '.join(p.nearest('dog'))}")
    h = p.learn(sentences)
    print(f"  surprise {h[0]:.2f} -> {h[-1]:.2f}")
    print(f"  after learning: {p.tidy():.0%} of the nearest words are from the same group")
    for w in ("dog", "pizza", "rome", "green"):
        print(f"  closest to {w}: {', '.join(p.nearest(w))}")

    print("\nHow many numbers")
    for numbers in (2, 4, 16):
        q = Points(sentences, numbers)
        q.learn(sentences)
        print(f"  {numbers:>2} numbers for each word: {q.tidy():.0%} tidy")

    print("\nA word with few sentences")
    few = [s for s in sentences if "rabbit" not in s] + [s for s in sentences if "rabbit" in s][:3]
    q = Points(few)
    q.learn(few)
    print(f"  only three sentences with rabbit; closest: {', '.join(q.nearest('rabbit'))}")


def nn_one_hot(i: int, n: int) -> torch.Tensor:
    return torch.nn.functional.one_hot(torch.tensor(i), n).float()


if __name__ == "__main__":
    main()
