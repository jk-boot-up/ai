"""Follows a scissor-and-glue machine through a text about bakers."""

from pieces import TEXT, Tokeniser, split_words


def main() -> None:
    print("Letters or words")
    words = split_words(TEXT)
    print(f"  {len(TEXT)} letters, {len(words)} words; {len(set(TEXT))} different letters, {len(set(words))} different words")

    t = Tokeniser(TEXT, 60)
    print("\nGlue what often stands side by side")
    for i in range(8):
        a, b = t.rules[i]
        print(f"  {a} + {b} -> {a + b}   ({t.often[i]} times)")

    print("\nThe text gets shorter")
    for steps in (0, 10, 30, 60):
        s = Tokeniser(TEXT, steps)
        print(f"  {steps:>2} rules: {len(s.pieces):>3} pieces, the text has {len(s.encode(TEXT)):>3} of them")

    print("\nCut a sentence")
    for s in ("the baker baked bread", "the walker was faster", "the tallest baker"):
        print(f"  {s:<24} {' '.join(t.cut(s))}")

    print("\nNumbers and back")
    s = "the oldest cake"
    print(f"  {s} -> {t.encode(s)} -> {t.decode(t.encode(s))}")
    print(f"  a letter it has never seen: {t.decode(t.encode('zebra'))}")

    print("\nHow many r are in it")
    s = "the sweeter bread"
    print(f"  for the machine, \"{s}\" is {len(t.encode(s))} numbers: {t.encode(s)}")


if __name__ == "__main__":
    main()
