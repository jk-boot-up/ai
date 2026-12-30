"""Follows a bakery on the day when one till begins to count in cents."""

from door import Archive, Rules, at_the_door, compare, day, takings


def main() -> None:
    good = [r for d in range(1, 5) for r in day(d)]
    print("Four quiet days")
    print("  takings: " + ", ".join(f"{takings(day(d)):,.0f}" for d in range(1, 5)) + " euros")

    today = day(5)
    print("\nThe day the data changed")
    print(f"  takings on day 5: {takings(today):,.0f} euros")
    print("  no error message, and all programs are running")

    rules = Rules(good)
    door = at_the_door(today, rules)
    print("\nA guard at the door")
    print(f"  learned from {len(good):,} good rows: a price lies between {rules.range['price'][0]:.2f} and {rules.range['price'][1]:.2f}")
    print(f"  day 4: {len(at_the_door(day(4), rules)['outside'])} rows have to wait outside")
    print(f"  day 5: {len(door['outside'])} rows have to wait outside")
    for why, n in sorted(door["why"].items(), key=lambda t: -t[1]):
        print(f"    {why}: {n}")

    print("\nStop or let through")
    print(f"  {len(door['outside']) / len(today):.0%} are bad, more than 5%, so everything stops: {'yes' if door['stop'] else 'no'}")
    print(f"  they all come from till {', '.join(str(t) for t in sorted({r['till'] for r in door['outside']}))}")

    archive = Archive()
    first = archive.keep(today, "as delivered")
    repaired = [{**r, "price": round(r["price"] / 100, 2)} if r["till"] == 3 else r for r in today]
    repaired = [r for r in repaired if r["kind"]]
    second = archive.keep(repaired, "cents turned into euros")
    print("\nEvery state has a name")
    for name, note in archive.history:
        print(f"  {name}  {note}: {takings(archive.fetch(name)):,.0f} euros")
    print(f"  keep the same again: {archive.keep(today, 'again')}, still {len(archive.box)} states in the archive")

    print("\nWhat is different")
    print("  " + ", ".join(f"{k}: {v}" for k, v in compare(archive.fetch(first), archive.fetch(second)).items()))
    left = at_the_door(repaired, rules)
    print(f"  after the repair, {len(left['outside'])} rows have to wait outside")


if __name__ == "__main__":
    main()
