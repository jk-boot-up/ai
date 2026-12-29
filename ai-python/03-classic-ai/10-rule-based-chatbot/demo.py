"""Follows a talk between a person and a listener that only turns words round."""

from listener import PATTERNS, Listener, turn


def talk(listener: Listener, *sentences: str) -> None:
    for sentence in sentences:
        print(f"  person:   {sentence}")
        print(f"  listener: {listener.reply(sentence)}")


def main() -> None:
    print("A good listener")
    listener = Listener()
    talk(listener, "I am sad today.", "My boss does not like me.", "Because I am always late.")

    print("\nThe trick: a pattern with a blank")
    pattern = PATTERNS[0]
    print(f"  the pattern: {pattern.text}")
    print(f"  the sentence: I am sad today; the star is: {pattern.match('I am sad today')}")
    print(f"  the answer: {pattern.answers[0]}")

    print("\nTurning the words round")
    for words in ("angry with my brother", "afraid that you leave me"):
        print(f"  {words} -> {turn(words)}")

    print("\nWhen nothing fits")
    talk(listener, "The weather was nice.", "Yesterday it rained.")

    print("\nWhen several patterns fit")
    talk(listener, "I am tired of my computer.")

    print("\nNobody is at home")
    talk(listener, "I am a glass of water.", "I am not sad.", "My name is Eve. What is my name?")


if __name__ == "__main__":
    main()
