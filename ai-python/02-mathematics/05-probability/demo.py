"""Follows a person with a positive test, and finds out how worried they should be."""

from chances import Checkup, after_another_positive, count_people, ill_if_positive, try_it_out

TEST = Checkup(ill=0.01, found=0.90, false_alarm=0.09)


def main() -> None:
    print("A test with a good name")
    print(f"  the illness: {TEST.ill:.0%} of all people have it")
    print(f"  the test finds {TEST.found:.0%} of the ill people")
    print(f"  it also alarms {TEST.false_alarm:.0%} of the healthy people, for nothing")

    print("\nCounting a thousand people")
    groups = count_people(TEST, 1000)
    for name, number in groups.items():
        print(f"  {name:<20} {round(number):>4}")

    print("\nHow many of the positive ones are ill")
    positive = groups["ill and found"] + groups["healthy but alarmed"]
    print(f"  positive tests: {round(groups['ill and found'])} ill and {round(groups['healthy but alarmed'])} healthy, together {round(positive)}")
    print(f"  the chance to be ill after a positive test: {ill_if_positive(TEST):.0%}")

    print("\nTrying it out")
    for people in (100, 10_000, 200_000):
        print(f"  {people:>7,} made-up people: {try_it_out(TEST, people, seed=4):.1%} of the positive ones are ill")
    print(f"  worked out: {ill_if_positive(TEST):.1%}")

    print("\nNew knowledge changes the chance")
    print(f"  before any test:              {TEST.ill:.0%}")
    print(f"  after a positive test:        {ill_if_positive(TEST):.0%}")
    print(f"  after another positive test:  {after_another_positive(TEST):.0%}")

    print("\nThe same test, other people")
    for name, share in (("rare, 1 in 1,000", 0.001), ("usual, 1 in 100", 0.01), ("in a hospital, 1 in 3", 1 / 3)):
        print(f"  {name:<22} a positive test means {ill_if_positive(Checkup(share, 0.9, 0.09)):.0%}")


if __name__ == "__main__":
    main()
