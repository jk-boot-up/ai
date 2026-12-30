"""Follows a hero through three rooms, with a guardian, a storyteller and a painter."""

from dungeon import STONES, Guardian, Master, evening, honest, in_words, person, ready

ROOMS = ["a cave of ice", "a garden at night", "a kitchen of a dragon"]
GAMES = (0, 60, 3000)


def main() -> None:
    guardians = [Guardian(g) for g in GAMES]
    print("A guardian who teaches himself")
    print(f"  {STONES} stones, take one, two or three, and whoever takes the last one wins")
    for g, who in zip(GAMES, guardians, strict=True):
        print(f"  after {g:>5,} games against himself: finds the winning move in {who.perfect():.0%} of all situations")
    print(f"  {STONES} stones: he takes {guardians[-1].move(STONES)}; 7 stones: he takes {guardians[-1].move(7)}")

    m = Master(ready(), guardians)
    r = m.play(ROOMS[0], person(0.9, 1), True)
    print("\nThe first room")
    print(f"  {r['room']}, and the guardian has level {r['level']}")
    print(f"  stones left after each move: {', '.join(map(str, r['stones']))}")
    print(f"  the hero has {'won' if r['won'] else 'lost'}")
    print(f"  {r['story']}")

    print("\nThe painter")
    print(f"  asked for: {in_words(r['wish'])}")
    for line in r["picture"]:
        print(f"    {line}")
    print(f"  the judge: {'exactly that' if r['right'] else 'something else'}")

    print("\nTwo more rooms")
    all_ = [r]
    for i, room in enumerate(ROOMS[1:]):
        r = m.play(room, person(0.9, 2 + i), i == 1)
        all_.append(r)
        print(f"  {room}, level {r['level']}: {'won' if r['won'] else 'lost'}")
        print(f"    {r['story']}")
    print(f"  in the bag: {', '.join(m.bag) or 'nothing'}")

    print("\nStory and truth")
    print(f"  stories that agree with the books: {sum(honest(r['story'], r['won'], r['wish']) for r in all_)} of {len(all_)}")
    print(f"  pictures that show what was asked for: {sum(r['right'] for r in all_)} of {len(all_)}")

    print("\nNot too easy, and not too difficult")
    for name, care in (("a beginner", 0.3), ("a good player", 0.8)):
        print(f"  {name}: wins {evening(care, False, guardians):.0%} against the strongest one, and {evening(care, True, guardians):.0%} if he adapts")


if __name__ == "__main__":
    main()
