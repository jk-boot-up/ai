"""Follows the search for a lost key through a strange flat."""

from seeker import FLAT, Forgetful, World, fixed_plan, loop


def main() -> None:
    w = World()
    print("A strange flat")
    sees = w.look_around()
    print(f"  I am in the {sees['room']}, there are doors to: {', '.join(sees['doors'])}")
    print(f"  here I can look into: {', '.join(sees['places'])}")
    print(f"  there are {len(FLAT)} rooms and {sum(len(r['places']) for r in FLAT.values())} places, but I do not know that yet")

    print("\nA fixed plan")
    found, steps = fixed_plan(World())
    print(f"  {steps} steps, and the key was {'found' if found else 'not found'}")

    print("\nThink, act, look")
    found, log = loop(w)
    for thought, action, result in log:
        print(f"  {thought}: {action} -> {result}")
    print(f"  {len(log)} steps, and the key was {'found' if found else 'not found'}")

    print("\nA door is locked")
    found, log = loop(World({"bedroom"}))
    bad = next(i for i, (_, _, r) in enumerate(log) if r == "that does not work")
    print(f"  {log[bad][1]} -> {log[bad][2]}")
    print(f"  after that: {log[bad + 1][1] if bad + 1 < len(log) else 'nothing'}")
    print(f"  then it goes back: {', '.join(a for t, a, _ in log if t == 'I have left something out')}")
    print(f"  after {len(log)} steps it stops, and says honestly: {'found' if found else 'I have looked everywhere'}")

    print("\nWithout a memory")
    found, log = loop(World(), 20, Forgetful())
    print(f"  {', '.join(a for _, a, _ in log[:4])} ...")
    print(f"  after {len(log)} steps, the limit stops it")


if __name__ == "__main__":
    main()
