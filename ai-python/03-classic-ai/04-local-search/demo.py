"""Follows a teacher who builds a timetable for forty pupils and ten courses in four hours."""

import random

from timetable import again_and_again, anneal, clashes, climb, random_start

COURSES = ["maths", "art", "music", "sport", "French", "history", "biology", "drama", "physics", "chess"]
HOURS = 4


def school(pupils: int, seed: int) -> dict[str, list[str]]:
    rng = random.Random(seed)
    return {f"pupil {i}": rng.sample(COURSES, 3) for i in range(pupils)}


def main() -> None:
    pupils = school(40, 3)
    print("Forty pupils, ten courses, four hours")
    print(f"  each pupil has chosen 3 courses, for example {', '.join(pupils['pupil 0'])}")
    print(f"  ways to place 10 courses in 4 hours: {HOURS ** len(COURSES):,}")

    rng = random.Random(1)
    start = random_start(COURSES, HOURS, rng)
    print("\nA first timetable by chance")
    print(f"  {clashes(start, pupils)} clashes")

    print("\nSmall changes for the better")
    end, changes = climb(start, pupils, HOURS)
    print(f"  after {changes} changes no single change helps any more: {clashes(end, pupils)} clashes")

    print("\nOther starts, other ends")
    best, ends = again_and_again(lambda: random_start(COURSES, HOURS, rng), pupils, HOURS, 20)
    print(f"  20 starts end with {', '.join(map(str, sorted(ends)))}")

    print("\nSometimes a step back")
    cooled = [clashes(anneal(random_start(COURSES, HOURS, rng), pupils, HOURS, 1500, rng), pupils) for _ in range(5)]
    print(f"  five walks that were allowed to get worse: {', '.join(map(str, sorted(cooled)))}")

    print("\nThe best timetable that was found")
    for hour in range(HOURS):
        print(f"  hour {hour + 1}: {', '.join(c for c in COURSES if best[c] == hour)}")
    print(f"  {clashes(best, pupils)} clashes")


if __name__ == "__main__":
    main()
