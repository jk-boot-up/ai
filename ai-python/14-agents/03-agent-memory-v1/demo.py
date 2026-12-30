"""Follows an assistant through a conversation on Monday, and the same assistant one week later."""

import tempfile
from pathlib import Path

from diary import MONDAY, QUESTIONS, Assistant, Diary, notice, score


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "diary.json"
        print("A conversation on Monday")
        for s in MONDAY[:4]:
            print(f"  {s}")
        print(f"  {len(MONDAY)} sentences in all")

        a = Assistant()
        for s in MONDAY:
            a.hear(s)
        print("\nOnly a short memory")
        print(f"  it still knows the last {a.short.room} sentences")
        for q, _ in QUESTIONS[:2]:
            print(f"  {q} {a.answer(q)}")
        print(f"  on the same evening: {score(a)} of {len(QUESTIONS)} right")
        print(f"  a week later, after a restart: {score(Assistant())} of {len(QUESTIONS)} right")

        a = Assistant(Diary(file))
        print("\nWrite down what matters")
        for s in MONDAY[1:4]:
            print(f"  {s} -> {', '.join(f'{t}: {v}' for t, v in notice(s)) or 'nothing to remember'}")
        for s in MONDAY:
            a.hear(s)
        print(f"  {len(MONDAY)} sentences, and {len(a.diary.facts)} notes")

        b = Assistant(Diary(file))
        print("\nOne week later")
        for q, _ in QUESTIONS[:3]:
            print(f"  {q} {b.answer(q)}")
        print(f"  {score(b)} of {len(QUESTIONS)} right")

        b.hear("I moved to Porto.", "the next Monday")
        c = Assistant(Diary(file))
        print("\nWhen something changes")
        print(f"  I moved to Porto. Where do I live? {c.answer('Where do I live?')}")
        print(f"  in the diary: {', then '.join(e['value'] for e in c.diary.facts['town'])}")

        c.diary.forget("allergy")
        print("\nForget it")
        print(f"  What cake can I eat? {Assistant(Diary(file)).answer('What cake can I eat?')}")
        print(f"  the word nuts is still in the file: {'nuts' in file.read_text()}")


if __name__ == "__main__":
    main()
