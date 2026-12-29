"""Follows a guessing game: one player thinks of an animal, the other may only ask questions with yes or no."""

from questions import average_questions, best_questions, cross_entropy, entropy, information

EQUAL = {"dog": 0.25, "cat": 0.25, "horse": 0.25, "owl": 0.25}
REAL = {"dog": 0.5, "cat": 0.25, "horse": 0.125, "owl": 0.125}


def main() -> None:
    print("Four animals, all equally likely")
    print("  is it a dog or a cat? then: is it the first of the two?")
    print(f"  always {average_questions(EQUAL, best_questions(EQUAL)):g} questions, because 2 times 2 is 4")

    print("\nHow surprising is an answer")
    for name, chance in (("the sun rises", 1.0), ("a coin shows heads", 0.5), ("one of four animals", 0.25), ("one of 1,024", 1 / 1024)):
        print(f"  {name:<20} {information(chance):>4.0f} bits")

    print("\nMost children think of a dog")
    for name, path in best_questions(REAL).items():
        print(f"  {name:<6} chance {REAL[name]:<6g} {len(path)} question{'s' if len(path) > 1 else ''}")
    print(f"  on average {average_questions(REAL, best_questions(REAL)):g} questions, less than 2")

    print("\nThe entropy is the limit")
    for name, chances in (("all equal", EQUAL), ("mostly dogs", REAL), ("always a dog", {"dog": 1.0})):
        print(f"  {name:<13} {entropy(chances):.2f} bits")

    print("\nThe price of a wrong belief")
    wrong = {"dog": 0.125, "cat": 0.125, "horse": 0.25, "owl": 0.5}
    print(f"  the truth is known:          {cross_entropy(REAL, REAL):.2f} bits")
    print(f"  all are believed equal:      {cross_entropy(REAL, EQUAL):.2f} bits")
    print(f"  owls are believed the most:  {cross_entropy(REAL, wrong):.2f} bits")

    print("\nHow a language model is judged")
    for chance in (0.9, 0.5, 0.01):
        print(f"  it gave the word that really came a chance of {chance:g}: surprise {information(chance):.2f} bits")


if __name__ == "__main__":
    main()
