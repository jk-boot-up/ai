"""Follows a family through a day in a strange town, until it begins to rain."""

from trip import SIGHTS, WISH, clock, let_the_model_plan, planner, understand, walk_through, worth


def show(plan: list[str], want: dict, **more) -> None:
    table, wrong = walk_through(plan, want, **more)
    for name, a, b in table:
        print(f"  {clock(a):>5} to {clock(b):>5}  {name}")
    print(f"  {'everything fits' if not wrong else 'wrong: ' + ', '.join(wrong)}")


def main() -> None:
    print("A wish in ordinary words")
    print(f"  {WISH}")
    want = understand(WISH)
    print(f"  from {want['start']} to {want['end']}, {want['euros']} euros, likes: {', '.join(want['likes'])}, must see: {', '.join(want['must_see'])}")

    print("\nThe model plans by itself")
    a = let_the_model_plan(want)
    show(a, want)

    print("\nA planner that calculates")
    b = planner(want)
    show(b, want)
    print(f"  {sum(SIGHTS[n][2] for n in b)} euros, and worth {worth(tuple(b), want):g} points")

    seen = b[:1]
    table, _ = walk_through(b, want)
    now, here = table[0][2], SIGHTS[b[0]][0]
    shut = next(n for n in b[1:] if n not in want["must_see"])
    print("\nThe plan changes")
    print(f"  at {clock(now)}, after the {seen[0]}, they hear that the {shut} is closed today")
    c = planner(want, (shut,), now, here, tuple(seen))
    left = want | {"euros": want["euros"] - sum(SIGHTS[n][2] for n in seen), "must_see": [m for m in want["must_see"] if m not in seen]}
    show(c, left, closed=(shut,), now=now, here=here)

    print("\nWhen it is impossible")
    tight = want | {"end": want["start"] + 1}
    print(f"  only one hour, and the castle: {planner(tight) or 'there is no such plan'}")


if __name__ == "__main__":
    main()
