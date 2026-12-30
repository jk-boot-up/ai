"""Follows the manual of a coffee machine under the scissors."""

from manual import MANUAL, QUESTIONS, Search, by_length, by_sentences, by_topic, grade, to_read, words


def main() -> None:
    question = QUESTIONS[0][0]
    print("A manual")
    print(f"  {MANUAL.count('# ')} headings, {len(words(MANUAL))} words")
    print(f"  the question: {question}?")

    ways = {"scissors": by_length(MANUAL), "with overlap": by_length(MANUAL, 200, 80), "whole sentences": by_sentences(MANUAL), "by topic": by_topic(MANUAL)}
    print("\nScissors with closed eyes")
    print(f"  {len(ways['scissors'])} pieces of 200 letters")
    print(f"  the piece it finds: ...{Search(ways['scissors']).best(question)}...")
    print(f"  complete answers: {grade(ways['scissors'])} of {len(QUESTIONS)}")

    print("\nA little overlap")
    print(f"  80 letters are in both neighbours: {len(ways['with overlap'])} pieces, complete answers: {grade(ways['with overlap'])} of {len(QUESTIONS)}")

    print("\nWhole sentences")
    print(f"  {len(ways['whole sentences'])} pieces, complete answers: {grade(ways['whole sentences'])} of {len(QUESTIONS)}")
    print(f"  the piece it finds: {Search(ways['whole sentences']).best(question)}")

    print("\nOne topic, one piece")
    print(f"  {len(ways['by topic'])} pieces, complete answers: {grade(ways['by topic'])} of {len(QUESTIONS)}")
    print(f"  the piece it finds: {Search(ways['by topic']).best(question)}")

    print("\nHow large")
    print("  letters   pieces   complete   words to read")
    for n in (100, 200, 400, 3000):
        pieces = by_topic(MANUAL, n) if n < 3000 else [MANUAL]
        name = f"{n}" if n < 3000 else "all"
        print(f"  {name:>7}   {len(pieces):>6}   {grade(pieces):>8}   {to_read(pieces):>13.0f}")


if __name__ == "__main__":
    main()
