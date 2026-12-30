"""Follows eleven questions to a model that chooses its tools by the cards."""

import json

from toolbox import BAD, GOOD, QUESTIONS, run, score, talk_to


def show(question: str) -> None:
    said, used = talk_to(question)
    print(f"  {question}")
    for name, given, result in used:
        print(f"    {name} {json.dumps(given)} -> {result}")
    print(f"    {said}" if used else f"    no tool: {said}")


def main() -> None:
    print("A card for each tool")
    for _, c in GOOD.values():
        f = c["function"]
        print(f"  {f['name']}: {f['description']}")
        print(f"    needs {', '.join(f'{k} ({v["type"]})' for k, v in f['parameters']['properties'].items())}")

    print("\nThe model fills in the card")
    show(QUESTIONS[0][0])
    show(QUESTIONS[7][0])

    print("\nNo tool at all")
    show(QUESTIONS[9][0])

    print("\nCheck what was filled in")
    print(f"  weekday with the ninth of March -> {run(GOOD, 'weekday', {'day': 'the ninth of March'})}")
    print(f"  weekday without a day -> {run(GOOD, 'weekday', {})}")
    print(f"  weather -> {run(GOOD, 'weather', {})}")

    print("\nGood cards and bad cards")
    for name, box in (("good cards", GOOD), ("bad cards", BAD)):
        chosen, right = score(box)
        print(f"  {name}: the right choice {chosen} of {len(QUESTIONS)} times, right answers {right} of 8")


if __name__ == "__main__":
    main()
