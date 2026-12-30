"""Follows an agent at an order desk, and a referee who only believes the books."""

from referee import BOOKS, LONG, SHORT, TASKS, claims_a_change, summary, table, verdict, work


def main() -> None:
    print("The order desk")
    for k, v in list(BOOKS.items())[:3]:
        print(f"  order {k}: {v['what']} for {v['who']}, to {v['to']}, {v['state']}")
    print(f"  {len(BOOKS)} orders, and {len(TASKS)} customers")

    task, want = TASKS[2]
    r = work(task, LONG, 8)
    print("\nCompare the books")
    print(f"  {task}")
    for line in r["log"]:
        print(f"    {line}")
    print(f"    says: {r['said'] or 'nothing'}")
    print(f"  the referee: {verdict(r['books'], want)}")

    t = table()
    s = summary(t)
    print("\nFour settings")
    print("                         right   harm   answered   steps   pieces for each right one")
    for name, x in s.iterrows():
        print(f"  {name}  {x.right:>5.0f}   {x.harm:>4.0f}   {x.answered:>8.0f}   {x.steps:>5.1f}   {x.per_right:>26,.0f}")
    print(f"  always out of {len(TASKS)}")

    print("\nWhat goes wrong")
    for task, want in TASKS:
        r = work(task, SHORT, 8)
        if verdict(r["books"], want) != "right":
            print(f"  {task}")
            for line in r["log"][:4]:
                print(f"    {line}")
            print(f"    says: {r['said'] or 'nothing'}")
            print(f"    the referee: {verdict(r['books'], want)}")

    print("\nTask by task")
    p = t.pivot(index="task", columns="setting", values="verdict")[list(s.index)]
    for i, row in p.iterrows():
        print(f"  {sum(v == 'right' for v in row)} of {len(row)} settings right: {TASKS[i][0]}")

    print("\nSaid and done")
    false = [r["said"] for rules in (SHORT, LONG) for task, _ in TASKS if claims_a_change((r := work(task, rules, 8))["said"]) and r["books"] == BOOKS]
    print(f"  says that it has done something, but the books are as before: {len(false)} of {2 * len(TASKS)}")
    for said in false:
        print(f"    {said}")


if __name__ == "__main__":
    main()
