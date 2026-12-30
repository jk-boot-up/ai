"""Follows an evening in a kitchen with an assistant who only listens when she is called."""

import tempfile
from pathlib import Path

from nora import RATE, Nora, aloud, by_rule, save, spoken, train

EVENING = ["nora timer ten minutes", "nora note milk please", "nora note some rolls", "nora list all notes", "nora lamp on", "nora is it late"]
OPEN = ["nora name a tree", "nora make some tea for nine minutes", "nora all milk is off", "nora name a star"]


def main() -> None:
    n = Nora(train())
    print("One sentence, all the way")
    sound = spoken(EVENING[0], 11)
    heard = n.hear(sound)
    print(f"  the ear gets {len(sound):,} numbers, that is {len(sound) / RATE:.1f} seconds of sound")
    print(f"  it understands: {heard}")
    print(f"  the rule says: {', '.join(by_rule(heard.split()[1:]) or ('nothing',))}")
    print(f"  the kitchen: {n.obey(heard)}")

    print("\nAn evening in the kitchen")
    for i, s in enumerate(EVENING[1:]):
        print(f"  you:  {s}")
        print(f"  nora: {n.obey(n.hear(spoken(s, 20 + i)))}")

    print("\nWhen she has to think")
    for i, s in enumerate(OPEN):
        print(f"  you:  {s}")
        print(f"  nora: {n.obey(n.hear(spoken(s, 40 + i)))}")
    print(f"  the language model was needed {n.thought} times, and not at all in the evening before")

    print("\nOnly when she is called")
    before = (list(n.kitchen.notes), n.kitchen.lamp)
    for i, s in enumerate(("lamp off", "note salt please", "nora lamp off")):
        print(f"  {s}: {n.obey(n.hear(spoken(s, 60 + i))) or 'she says nothing'}")
    print(f"  on the list: {', '.join(n.kitchen.notes)}; that is {'the same' if n.kitchen.notes == before[0] else 'not the same'} as before")

    print("\nThirty strangers")
    for noise in (0.05, 0.15, 0.3):
        right = same = 0
        for k in range(30):
            s = EVENING[k % len(EVENING)]
            heard = n.hear(spoken(s, 1000 + k), noise)
            same += heard == s
            right += heard.split()[:1] == ["nora"] and by_rule(heard.split()[1:]) == by_rule(s.split()[1:])
        print(f"  noise {noise}: every word right {same} of 30, the right thing done {right} of 30")

    print("\nHer own voice")
    reply = n.kitchen.use("clock", "")
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "nora.wav"
        save(aloud(reply), file)
        print(f"  she says: {reply}")
        print(f"  a sound file with {file.stat().st_size:,} bytes, and nothing was sent anywhere")


if __name__ == "__main__":
    main()
