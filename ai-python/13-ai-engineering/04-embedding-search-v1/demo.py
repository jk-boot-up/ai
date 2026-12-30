"""Follows one question into a kitchen where no recipe contains its words."""

from recipes import QUESTIONS, RECIPES, Places, Shelf, right_kind, same_words, talk


def main() -> None:
    question = QUESTIONS[0][0]
    print("A kitchen full of recipes")
    print(f"  {len(RECIPES)} recipes, for example {RECIPES[0][0]}: {RECIPES[0][1]}")
    print(f"  the question: {question}")

    print("\nSearching for words")
    print(f"  recipes that share a word with it: {sum(same_words(question, t) > 0 for _, t in RECIPES)}")
    print(f"  questions that share a word with any recipe: {sum(any(same_words(q, t) for _, t in RECIPES) for q, _ in QUESTIONS)} of {len(QUESTIONS)}")

    sentences = talk()
    places = Places(sentences)
    print("\nWords get places")
    print(f"  {len(sentences):,} sentences heard, {len(places.words)} words, each with {places.place.shape[1]} numbers")
    for a, b in (("warm", "broth"), ("warm", "ice")):
        print(f"  {a} and {b}: {abs(places.alike(a, b)):.2f}")
    print(f"  nearest to thirsty: {', '.join(places.neighbours('thirsty'))}")

    shelf = Shelf(places, RECIPES)
    print("\nSearching by meaning")
    for q in (question, "quick because the kids are hungry", "i am so thirsty"):
        print(f"  {q:<34} -> {', '.join(name for name, _ in shelf.search(q))}")

    print("\nHow often is it right")
    good = sum(right_kind(shelf.search(q)[0][0], k) for q, k in QUESTIONS)
    print(f"  by the same words  0 of {len(QUESTIONS)}")
    print(f"  by meaning         {good} of {len(QUESTIONS)}")

    print("\nA small word is overlooked")
    for q in ("a cake with chocolate", "a cake without chocolate"):
        print(f"  {q:<26} -> {shelf.search(q)[0][0]}")


if __name__ == "__main__":
    main()
