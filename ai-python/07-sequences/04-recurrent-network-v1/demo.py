"""Follows a reader who goes through opinions word by word and must understand the little word not."""

from reader import BagOfWords, Reader, opinions


def main() -> None:
    data, new = opinions(600, 0), opinions(400, 1)
    words = sorted({w for s, _ in data for w in s})
    print("Opinions")
    for s, y in data[:4]:
        print(f"  {' '.join(s):<45} {'likes it' if y else 'does not like it'}")

    print("\nWithout the order")
    bag = BagOfWords(words)
    bag.fit(data)
    print(f"  only counting words: {bag.right(new):.0%} of the new opinions right")

    print("\nA memory that is written anew")
    net = Reader(words)
    h = net.read(["the", "film", "was"])
    print(f"  {len(h) - 1} words, {len(h)} states of the memory with {len(h[0])} numbers each; before the first word it is {'empty' if not h[0].any() else 'full'}")

    print("\nIt learns to read")
    print(f"  before: {net.right(new):.0%} right")
    net.fit(data)
    print(f"  after:  {net.right(new):.0%} right")

    print("\nWatch it read")
    for s in ("the film was not really good", "the film was really good and not long"):
        parts = s.split()
        print("  " + "  ".join(f"{w} {net.likes(parts[: i + 1]):.0%}" for i, w in enumerate(parts)))

    print("\nThe blame walks back through time")
    long = ["the", "film", "was", "not"] + ["very"] * 20 + ["good"]
    _, arrived = Reader(words).slopes(long, 0)
    print(f"  at the last word {arrived[-1]:.3f}, ten words earlier {arrived[-11]:.3f}, at the first word {arrived[0]:.4f}")
    print(f"  \"not\", then {1} small word, then good: likes it {net.likes('the film was not very good'.split()):.0%}")
    print(f"  \"not\", then {20} small words, then good: likes it {net.likes(long):.0%}")


if __name__ == "__main__":
    main()
