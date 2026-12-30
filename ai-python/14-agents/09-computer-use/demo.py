"""Follows a model through a web page that does not make it easy."""

from clerk import PEOPLE, fill_in, right
from page import SAVED, Browser, start


def main() -> None:
    server, address = start()
    b = Browser(address)
    print("A page as a list")
    for line in b.show().splitlines():
        print(f"  {line}")

    def show(log: list) -> None:
        for what, value, result in log:
            print(f"    {what}{f': {value}' if value else ''} -> {result}")

    wish, want = PEOPLE[1]
    ok, log = fill_in(address, wish, guard=False)
    print("\nOne thing at a time")
    print(f"  {wish}")
    show(log)

    wish, want = PEOPLE[0]
    ok, log = fill_in(address, wish, guard=False)
    print("\nWhat has arrived")
    print(f"  {wish}")
    show(log[-3:])
    print(f"  at the library: {', '.join(f'{k}: {v}' for k, v in SAVED[-1].items()) if ok else 'nothing'}")
    print(f"  is that right: {'yes' if ok and right(SAVED[-1], want) else 'no'}")

    ok, log = fill_in(address, wish)
    print("\nA guard looks over its shoulder")
    show([x for x in log if "never said" in x[2] or "Thank you" in x[2]] or log[-2:])
    print(f"  at the library: {', '.join(f'{k}: {v}' for k, v in SAVED[-1].items()) if ok else 'nothing'}")

    print("\nThree people")
    for name, guard in (("without a guard", False), ("with a guard", True)):
        runs = [(fill_in(address, w, guard=guard), SAVED[-1], want) for w, want in PEOPLE]
        good = sum(done and right(got, want) for (done, _), got, want in runs)
        print(f"  {name}: sent {sum(done for (done, _), _, _ in runs)} of 3, right {good} of 3, {sum(len(x) for (_, x), _, _ in runs) / 3:.0f} steps on average")

    print("\nA locked button")
    b = Browser(address)
    b.act(1, "Nora Berg")
    print(f"  name before: {b.items[0]['value']}")
    b.act(7)
    print(f"  after pressing {b.labels['clear']}: {b.items[0]['value'] or 'empty'}")
    print("  for the model, this button is locked")
    server.shutdown()


if __name__ == "__main__":
    main()
