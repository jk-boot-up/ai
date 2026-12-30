"""Follows a question to a desk that is first empty, then overloaded, and at last tidy."""

from desk import ALL, WARNING, WAYS, WORK, ask_for, card, exam, notes, only_the_end, whole, with_notes


def one_line(t: str) -> str:
    return " ".join(t.split())


def main() -> None:
    r = {name: exam(way) for name, way in WAYS.items()}
    print("An empty desk")
    print(f"  in which room is the person who looks after {WORK[4]}? {one_line(ask_for(4, [])[0])}")
    print(f"  right: {r['nothing'][0]} of 12")

    print("\nA mountain of paper")
    print(f"  {len(ALL)} cards, for example: {ALL[4]}")
    print(f"  right: {r['everything'][0]} of 12, {r['everything'][1]:.0f} pieces read for each question")

    print("\nOnly what is needed")
    print(f"  right: {r['the nearest three'][0]} of 12, {r['the nearest three'][1]:.0f} pieces read for each question")

    print("\nOne wrong card")
    print(f"  an old card lies on top: {card(4, old=True)}")
    print(f"  right: {r['three, and an old card'][0]} of 12")
    print(f"  with a warning in the rules: {exam(WAYS['three, and an old card'], warning=WARNING)[0]} of 12")
    print(f"  the program sorts out the old card before: {r['the nearest three'][0]} of 12")

    print("\nA long conversation")
    for name, a in (("everything", whole()), ("only the end", only_the_end()), ("the end and notes", with_notes())):
        print(f"  {name}, {a['read']} pieces: {one_line(a['message']['content'])}")
    print(f"  free notes: {one_line(notes(None))}")
    print(f"  notes in fields: {one_line(notes())}")


if __name__ == "__main__":
    main()
