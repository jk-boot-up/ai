"""Follows six small programs to a mechanic that is a language model."""

from mechanic import PROGRAMS, healed, repair, test


def main() -> None:
    print("Six patients")
    for name, (code, tests) in PROGRAMS.items():
        print(f"  {name:<8} {len(test(code, tests))} of {len(tests)} tests fail, for example: {test(code, tests)[0]}")

    ok, log = repair("largest")
    print("\nRead, repair, test")
    for code, failed in log:
        for line in code.splitlines():
            print(f"  {line}")
        print(f"  -> {failed[0] if failed else 'all tests pass'}")

    print("\nTry again")
    for name in PROGRAMS:
        ok, log = repair(name)
        print(f"  {name:<8} {'repaired' if ok else 'not repaired'}, {len(log)} {'attempt' if len(log) == 1 else 'attempts'}")

    print("\nWhat the complaint is worth")
    n = len(PROGRAMS)
    for most in (1, 2, 4):
        print(f"  at most {most} attempts: with the complaint of the tests {healed(most)} of {n}, only told that it is wrong {healed(most, False)} of {n}")

    print("\nIn a room of its own")
    print(f"  a program that never ends: {test('while True: pass', ['1 == 1'])[0]}")
    print(f"  a program that breaks: {test('def f(): return 1 / 0', ['f() == 1'])[0]}")


if __name__ == "__main__":
    main()
