"""Follows the library while it cuts a small book, foreign words and emojis into pieces."""

from pieces import book, handful, shown, train, with_frame


def main() -> None:
    texts = book()
    print("A small book")
    print(f"  {len(texts):,} sentences, for example: {texts[0]}")

    print("\nHow many pieces")
    for size in (259, 300, 400, 600):
        t = train(texts, size)
        n = sum(len(e.ids) for e in t.encode_batch(texts))
        print(f"  {t.get_vocab_size():>3} pieces: {n / len(texts):.1f} for each sentence")

    print("\nCut it")
    t = train(texts, 400)
    for s in ("the old baker baked the bread.", "the youngest baker rebaked it."):
        print(f"  {' '.join(shown(t, s))}")

    print("\nNothing is unknown")
    for s in ("Käse", "日本", "🙂"):
        ids = t.encode(s).ids
        print(f"  {s} -> {len(ids)} pieces -> {t.decode(ids)}; {len(s.encode())} bytes")

    print("\nA fair price")
    for s in ("the baker baked the bread", "der Bäcker backte das Brot"):
        print(f"  {len(t.encode(s).ids):>2} pieces: {s}")

    print("\nReady for a network")
    with_frame(t)
    ids, mask = handful(t, ["the doctor finished.", "my grandmother painted the bread."])
    print(f"  {t.decode(ids[0], skip_special_tokens=False)}")
    print(f"  both have the length {len(ids[0])}; real are {sum(mask[0])} and {sum(mask[1])}")


if __name__ == "__main__":
    main()
