"""Follows a guest who comes back after a week."""

import tempfile
from pathlib import Path

from memory import MONDAY, QUESTIONS, WORTH, Memory, answer, score, take_note


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "guests.db"
        notes = [take_note(s) for s in MONDAY]
        print("What is worth remembering")
        for s, n in zip(MONDAY, notes, strict=True):
            print(f"  {s} -> {n[0] if n else "nothing"}")
        print(f"  decided as a person would: {sum((n is not None) == w for n, w in zip(notes, WORTH, strict=True))} of {len(MONDAY)}")

        m = Memory(file)
        for n in filter(None, notes):
            m.add(*n, "Monday")
        again = Memory(file)
        print("\nOne week later")
        q = QUESTIONS[0][0]
        print(f"  {q}")
        print(f"  without a memory: {answer(q, [])}")
        for s, _, n in again.search(q, 2):
            print(f"    found: {n} {s:.2f}")
        print(f"  with a memory: {answer(q, [n for _, _, n in again.search(q)])}")

        print("\nSix questions")
        for q, _want in QUESTIONS:
            print(f"  {q} {answer(q, [n for _, _, n in again.search(q)])}")
        print(f"  right: {score(again)} of {len(QUESTIONS)}")

        print("\nWhen something changes")
        for new in ("We have sold the house, and moved to Porto.", "We have got a cat called Milo."):
            old = again.hear(new, "the next Monday")
            print(f"  {new} -> {again.all()[-1][0]}, {'replaces: ' + old[0] if old else 'one more note'}")
        q = "Where is the new home of the guest?"
        print(f"  {q} {answer(q, [n for _, _, n in again.search(q)])}")
        print(f"  notes in the file: {len(again.all())}")


if __name__ == "__main__":
    main()
