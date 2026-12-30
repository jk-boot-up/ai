"""Follows a letter to a model that is asked in four different ways."""

from letters import LETTERS, WAYS, bad, clear, exam, words
from model import ask


def short(text: str, n: int = 90) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[:n] + " ..."


def main() -> None:
    letter = LETTERS[0][0]
    results = {name: exam(way) for name, way in WAYS.items()}
    print("Asked in a hurry")
    print(f"  asked:    {bad(letter)[0]['content']}")
    print(f"  answered: {short(ask(bad(letter), 40))}")
    print(f"  answers that fit into a tray: {results['in a hurry'][0]} of {len(LETTERS)}")

    print("\nSay what you want")
    print(f"  asked:    {short(clear(letter)[0]['content'], 200)}")
    print(f"  answered: {ask(clear(letter), 40)}")
    print(f"  right: {results['clear'][1]} of {len(LETTERS)}")
    for text, got in results["clear"][2][:3]:
        print(f"    wrong, {got}: {text}")

    print("\nExplain the words")
    print(f"  right: {results['explained'][1]} of {len(LETTERS)}")
    for text, got in results["explained"][2][:3]:
        print(f"    wrong, {got}: {text}")

    print("\nShow examples")
    print(f"  right: {results['with examples'][1]} of {len(LETTERS)}")
    for text, got in results["with examples"][2][:3]:
        print(f"    wrong, {got}: {text}")

    print("\nCompare all four")
    print("  way             usable   right   words to read")
    for name, way in WAYS.items():
        print(f"  {name:<14}  {results[name][0]:>6}   {results[name][1]:>5}   {words(way):>13}")


if __name__ == "__main__":
    main()
