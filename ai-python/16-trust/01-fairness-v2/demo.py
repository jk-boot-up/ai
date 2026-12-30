"""Follows a bank that measures every group, and then every combination of groups."""

from bench import COLUMNS, afterwards, both, clerks, gap, measure, people, plain, right, while_learning


def main() -> None:
    p, new = people(), people(8000, 7)
    old = plain(p, clerks(p))
    yes = old.predict(new[COLUMNS])
    print("Each group by itself")
    for g in ("part", "age"):
        for name, r in measure(new, yes, [g]).iterrows():
            print(f"  {name:<7} {r['good']:.0%} of the good payers get a loan")

    print("\nTwo things at once")
    for (a, b), r in measure(new, yes, ["part", "age"]).iterrows():
        print(f"  {a + ', ' + b:<14} {int(r['people']):>5,} people, {r['good']:.0%} of the good payers get a loan")
    print(f"  the gap: {gap(new, yes, ['part', 'age']):.0%}")

    rows = [("nothing done", yes), ("better answers", plain(p, p["pays"]).predict(new[COLUMNS]))]
    for allowed in (0.1, 0.01):
        rows.append((f"while learning, {allowed:.0%} allowed", while_learning(p, p["pays"], allowed).predict(new[COLUMNS], random_state=0)))
    rows.append(("a limit for each group", afterwards(plain(p, p["pays"]), p, p["pays"]).predict(new[COLUMNS], sensitive_features=both(new), random_state=0)))
    print("\nThree places to step in")
    print("                               right   gap")
    for name, y in rows:
        print(f"  {name:<28} {right(new, y):.1%}   {gap(new, y, ['part', 'age']):>3.0%}")

    print("\nSmall groups are uncertain")
    for n in (100, 1000, 8000):
        gaps = [gap(q := people(n, s), plain(p, p["pays"]).predict(q[COLUMNS]), ["part"]) for s in range(20, 40)]
        print(f"  {n:>5,} people: the gap between hill and valley is between {min(gaps):.0%} and {max(gaps):.0%}")


if __name__ == "__main__":
    main()
