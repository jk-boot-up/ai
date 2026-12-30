"""Follows three customers through a shop with two shop assistants and a boss."""

from shop import ByMeaning, ByWords, first_right, questions, ranking, second_look, shelf, together


def main() -> None:
    articles = shelf()
    texts, asked = [a["text"] for a in articles], questions(articles)
    print("Three customers")
    print(f"  {len(articles)} articles, for example: {texts[0]}")
    for kind, qs in asked.items():
        print(f"  {kind}: {qs[0][0]}")

    words, meaning = ByWords(texts), ByMeaning(texts)

    def by_words(q: str) -> list[int]:
        return ranking(words.scores(q))

    def by_meaning(q: str) -> list[int]:
        return ranking(meaning.scores(q))

    def both(q: str) -> list[int]:
        return together(by_words(q), by_meaning(q))

    def looked(q: str) -> list[int]:
        return second_look(q, both(q)[:20], articles)

    print("\nTwo shop assistants")
    for name, way in (("by words", by_words), ("by meaning", by_meaning)):
        print(f"  {name:<11} " + ", ".join(f"{k} {first_right(way, qs):.0%}" for k, qs in asked.items()))

    print("\nThey work together")
    print("  both        " + ", ".join(f"{k} {first_right(both, qs):.0%}" for k, qs in asked.items()))

    q = asked["with a wish"][0][0]
    print("\nA second look")
    print(f"  the question: {q}")
    print(f"  first before: {texts[both(q)[0]]}")
    print(f"  first after:  {texts[looked(q)[0]]}")
    print("  with a second look: " + ", ".join(f"{k} {first_right(looked, qs):.0%}" for k, qs in asked.items()))

    print("\nHow many for the second look")
    for n in (1, 5, 20, len(articles)):
        print(f"  {n:>2} candidates: {first_right(lambda q, n=n: second_look(q, both(q)[:n], articles), asked['with a wish']):.0%} of the wishes fulfilled")


if __name__ == "__main__":
    main()
