"""Follows letters to a company, which have to go into the right drawer."""

from spam import letters, rival, sorter, strongest


def main() -> None:
    texts, topics = letters(300, 1)
    new, truth = letters(2000, 2)
    print("Letters and drawers")
    for text, topic in list(zip(texts, topics, strict=True))[:3]:
        print(f"  {topic}: {text}")

    model = sorter().fit(texts, topics)
    print("\nWords become columns")
    table = model[0].transform(texts)
    print(f"  {table.shape[0]} letters, {table.shape[1]} different words, only {table.nnz / table.shape[0] / table.shape[1]:.0%} of the table is not zero")

    print("\nThe drawers")
    print(f"  {model.score(new, truth):.0%} of 2,000 new letters go into the right drawer; guessing: 33%")
    for topic in ("bill", "delivery", "password"):
        print(f"  {topic:<9} the strongest words: {', '.join(strongest(model, topic))}")

    print("\nOne letter")
    letter = "hello the parcel never came and i want a refund"
    chances = model.predict_proba([letter])[0]
    print(f"  {letter}")
    print("  " + ", ".join(f"{t} {p:.0%}" for t, p in zip(model.classes_, chances, strict=True)))

    print("\nSmall changes, and a rival")
    for name, m in (("counted words", sorter()), ("weighed words", sorter(weighed=True)), ("words and pairs", sorter(pairs=True)), ("logistic regression", rival())):
        print(f"  {name:<20} {m.fit(texts, topics).score(new, truth):.1%}")

    print("\nWith very few examples")
    for n in (10, 30, 100):
        few = letters(n, 3)
        print(f"  {n:>3} letters: naive Bayes {sorter().fit(*few).score(new, truth):.0%}, logistic regression {rival().fit(*few).score(new, truth):.0%}")


if __name__ == "__main__":
    main()
