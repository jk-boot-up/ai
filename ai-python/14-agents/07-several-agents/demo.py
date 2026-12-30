"""Follows posters between a writer, a checker and a coordinator."""

from team import JOBS, MOST, checker, checks_itself, coordinator, finished, order, writer


def main() -> None:
    first = [writer(j) for j in JOBS]
    print("A writer alone")
    print(f"  the task: {order(JOBS[0])}")
    print(f"  the draft: {first[0]}")

    print("\nSomebody who only checks")
    print(f"  the printer says: at most {MOST} words, and no exclamation marks")
    for j, d in zip(JOBS[:3], first[:3], strict=True):
        print(f"  {j['what']}: {checker(j, d) or 'nothing to complain about'}")

    log = max((coordinator(j) for j in JOBS), key=len)
    print("\nBack and forth")
    for draft, complaint in log:
        print(f"  writer: {draft}")
        print(f"  checker: {complaint or 'good, it can be printed'}")

    print("\nHow many rounds")
    for most in (1, 2, 3, 4, 5):
        print(f"  at most {most} rounds: {finished(most)} of {len(JOBS)} posters are ready")
    n = sum(len(coordinator(j)) for j in JOBS)
    print(f"  {n} rounds altogether for {len(JOBS)} posters")

    last = [coordinator(j)[-1] for j in JOBS]
    print("\nThe writer checks itself")
    print("              ready, says the writer   ready, says the checker")
    print(
        f"  first draft   {sum(checks_itself(j, d) for j, d in zip(JOBS, first, strict=True)):>22}   {sum(not checker(j, d) for j, d in zip(JOBS, first, strict=True)):>23}"
    )
    print(f"  last draft    {sum(checks_itself(j, d) for j, (d, _) in zip(JOBS, last, strict=True)):>22}   {sum(not c for _, c in last):>23}")


if __name__ == "__main__":
    main()
