"""Follows a taxi driver without a map who learns a town by driving around in it."""

from taxi import ACTIONS, Driver, Town, exam, school


def main() -> None:
    print("A taxi without a map")
    print(f"  {Town.situations} situations and {len(ACTIONS)} actions: a table with {Town.situations * 6:,} numbers, all of them zero")
    town, driver = Town(1), Driver()
    s = town.new()
    print(f"  the taxi is at row {town.r}, column {town.c}; the guest waits at place {town.guest} and wants to go to place {town.goal}")

    print("\nOne lesson")
    s2, pay, done = town.act(5)
    surprise = driver.learn(s, 5, pay, s2, done)
    print(f"  sets down a guest who is not there: {pay:.0f}; surprise {surprise:.0f}, so the number becomes {driver.q[s, 5]:.0f}")

    print("\nDay after day")
    for rides in (0, 100, 500, 1000, 3000):
        d, _ = school(rides)
        e, n = exam(d)
        print(f"  after {rides:>5,} rides: earns {e:>7.1f}, {n:>5.1f} steps for each ride")

    print("\nA ride, step by step")
    d, _ = school(3000)
    town = Town(5)
    s, way, done = town.new(), [], False
    while not done and len(way) < 30:
        a = d.choose(s)
        way.append(ACTIONS[a])
        s, _, done = town.act(a)
    print("  " + ", ".join(way))

    print("\nHow curious should it be")
    for curious in (0.0, 0.1, 0.8):
        d, earned = school(600, curious=curious)
        print(f"  {curious:>4.0%} at random: earned {sum(earned) / 600:>7.1f} for each ride while learning, {exam(d)[0]:>7.1f} in the exam")


if __name__ == "__main__":
    main()
