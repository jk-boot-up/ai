"""Follows the inventor of a smoke alarm, who has to decide how sensitive it shall be."""

import random

from alarm import Counts, area, cheapest, count, roc


def nights(n: int, seed: int) -> tuple[list[float], list[bool]]:
    """The smoke in n nights. In 2 of 100 nights there is a fire; burnt toast makes smoke, too."""
    rng = random.Random(seed)
    fire = [rng.random() < 0.02 for _ in range(n)]
    return [round(max(0.0, rng.gauss(7, 1.8) if f else rng.gauss(2.5, 1.5)), 1) for f in fire], fire


def line(name: str, c: Counts) -> str:
    return f"  {name:<11} found {c.found:>3}, missed {c.missed:>3}, false alarms {c.false_alarm:>4}: right {c.right:.0%}, precision {c.precision:.0%}, recall {c.recall:.0%}"


def main() -> None:
    smoke, fire = nights(5000, 1)
    print("Five thousand nights")
    print(f"  {sum(fire)} nights with a fire, {len(fire) - sum(fire)} quiet ones")

    print("\nThe laziest alarm in the world")
    print(line("never rings", count(smoke, fire, 99)))

    print("\nTwo better questions")
    c = count(smoke, fire, 5)
    print(line("limit 5", c))
    print(f"  of {c.found + c.false_alarm} alarms, {c.found} were real; of {c.found + c.missed} fires, {c.found} were found")

    print("\nMore sensitive, or less")
    for limit in (3, 4, 5, 6, 7):
        c = count(smoke, fire, limit)
        print(line(f"limit {limit}", c) + f", both {c.f1:.2f}")

    print("\nWhat does a mistake cost")
    for missed in (20, 1000):
        limit = cheapest(smoke, fire, missed, 1)
        print(f"  a missed fire is as bad as {missed:>4} false alarms: limit {limit:g}, {count(smoke, fire, limit).missed} missed, {count(smoke, fire, limit).false_alarm} false alarms")

    print("\nOne number for all limits")
    rng = random.Random(0)
    print(f"  this alarm: {area(roc(smoke, fire)):.2f}; an alarm that guesses: {area(roc([rng.random() for _ in smoke], fire)):.2f}; a perfect one: {area(roc([float(f) for f in fire], fire)):.2f}")


if __name__ == "__main__":
    main()
