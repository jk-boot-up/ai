"""Follows a mechanic who knows nothing about programs, but has good tests."""

from mechanic import PROGRAMS, repair, test


def main() -> None:
    code, tests = PROGRAMS["largest"]
    print("A broken program")
    for line in code.splitlines():
        print(f"  {line}")

    print("\nThe tests complain")
    for f in test(code, tests):
        print(f"  {f}")

    new, log, tried = repair(code, tests)
    print("\nTry, and test again")
    print(f"  after {tried} attempts, all tests pass")
    print(f"  {log[0]}")

    print("\nFive patients")
    for name, (code, tests) in PROGRAMS.items():
        new, log, tried = repair(code, tests)
        print(f"  {name:<9} {tried:>5} attempts: {'; then '.join(log) if new else 'not repaired'}")

    code, tests = PROGRAMS["shipping"]
    print("\nToo few tests")
    new, log, tried = repair(code, tests[1:2])
    print(f"  with a single test, shipping(50) gives 0: {log[0]}")
    print(f"  this one test passes: {not test(new, tests[1:2])}")
    print(f"  but: {(test(new, [*tests, ('shipping(10)', 5)]) or ['nothing is wrong'])[0]}")


if __name__ == "__main__":
    main()
