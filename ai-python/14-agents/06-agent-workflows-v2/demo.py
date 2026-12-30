"""Follows five handwritten letters through an office with a library for processes."""

import tempfile
from pathlib import Path

from office import LETTERS, Bank, Office, PowerCut


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        file, bank = Path(folder) / "office.db", Bank()
        o = Office(file, bank)

        bank.cut = True
        print("The power goes off")
        try:
            o.start("case A")
        except PowerCut:
            print(f"  case A: {bank.paid['case A']} euros were paid, and then it went dark")
        o.db.close()

        o = Office(file, bank)
        c, at = o.state("case A")
        print("\nGo on where you were")
        print(f"  after the restart: done so far: {', '.join(c['log'])}; next: {at}")
        o.go_on("case A")
        print(f"  the bank was asked {bank.orders} times, and has paid {len(bank.paid)} time")

        for name in list(LETTERS)[1:]:
            o.start(name)
        print("\nThe model reads, the rules decide")
        for name, letter in LETTERS.items():
            c, at = o.state(name)
            print(f"  {letter}")
            print(f"    {c['what']}, {c['euros']} euros, receipt {c['receipt']} -> {at if at != 'finished' else c['log'][-1]}")

        o.db.close()
        o = Office(file, bank)
        o.decide("case B", True, "Maria")
        o.decide("case E", False, "Maria")
        print("\nA person decides")
        for name in ("case B", "case E"):
            print(f"  {name}: {', then '.join(o.state(name)[0]['log'])}")
        print(f"  paid in total: {sum(bank.paid.values())} euros")

        states = list(o.app.get_state_history(o.at("case B")))
        print("\nLook back")
        print(f"  case B has left {len(states)} states behind")
        early = next(s for s in reversed(states) if s.next == ("check",))
        print(f"  after reading, it said: {early.values['euros']} euros, next: {early.next[0]}")
        o.db.close()


if __name__ == "__main__":
    main()
