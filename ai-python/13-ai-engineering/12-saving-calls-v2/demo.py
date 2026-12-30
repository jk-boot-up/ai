"""Follows the counter of a library with a memory that survives the night."""

import tempfile
from pathlib import Path

from cache import ALL, Cache, Shop, crowd, day, really_the_same
from model import places


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "memory.db"
        evening = Shop()
        Cache(file, evening).ask(ALL[0][0])
        morning = Shop()
        Cache(file, morning).ask(ALL[0][0])
        print("It survives the night")
        print(f"  in the evening: {evening.calls} call for: {ALL[0][0]}")
        print(f"  switched off and on again, the same question: {morning.calls} calls")

        print("\nTwenty at the same moment")
        print(f"  20 people ask the same thing at once: {crowd(Path(folder) / 'crowd.db')} call")

    x = places([q for q, _ in ALL])
    print("\nAlike by meaning")
    for a, b in ((0, 1), (4, 5), (4, 8)):
        print(f"  {ALL[a][0]} / {ALL[b][0]} {float(x[a] @ x[b]):.2f}")

    print("\nHow strict should it be")
    print("  limit   calls   wrong answers")
    for limit in (0.9, 0.7, 0.6, 0.5):
        calls, wrong = day(limit)
        print(f"  {limit:>5}   {calls:>5}   {wrong:>13}")
    print(f"  {len(ALL)} questions, and {len({w for _, w in ALL})} different things that people want to know")

    print("\nHave a second look")
    print(f"  {ALL[4][0]} / {ALL[8][0]} the same? {'yes' if really_the_same(ALL[8][0], ALL[4][0]) else 'no'}")
    calls, wrong = day(0.5, really_the_same)
    print(f"  limit 0.5 with a check by the small model at home: {calls} calls, {wrong} wrong answers")


if __name__ == "__main__":
    main()
