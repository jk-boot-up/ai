"""Follows five letters through a small office, with a power cut in the middle."""

import tempfile
from pathlib import Path

from office import LETTERS, Bank, PowerCut, Process


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        file, bank = Path(folder) / "office.json", Bank()
        p = Process(file, bank)
        for i, letter in enumerate(LETTERS):
            p.new(f"case {'ABCDE'[i]}", letter)
        print("Five letters")
        for name, c in p.cases.items():
            print(f"  {name}: {c['letter']}")

        first = [True]

        def cut(at: str) -> bool:
            return at == "pay" and bool(first) and first.pop()

        print("\nThe power goes off")
        try:
            p.go(cut)
        except PowerCut:
            print(f"  just after the payment of {bank.paid['case A']} euros, and before it was noted down")

        p = Process(file, bank)
        print("\nGo on where you were")
        print(f"  after the restart, case A is at: {p.where()['case A']}")
        p.go()
        print(f"  the bank was asked {bank.orders} times, and has paid {len(bank.paid)} cases")

        print("\nWho has to wait")
        for name, at in p.where().items():
            print(f"  {name}: {at}")

        p.decide("case B", True, "Maria")
        p.decide("case E", False, "Maria")
        p.go()
        print("\nA person decides")
        for name in ("case B", "case E"):
            print(f"  {name}: {', then '.join(p.cases[name]['log'])}")
        print(f"  paid in total: {sum(bank.paid.values())} euros")

        print("\nHow much is left for the person")
        for small in (0, 100, 400):
            q = Process(Path(folder) / f"try{small}.json", Bank(), small)
            for i, letter in enumerate(LETTERS):
                q.new(str(i), letter)
            q.go()
            print(f"  up to {small:>3} euros without asking: a person looks at {list(q.where().values()).count('wait for a person')} of {len(LETTERS)} cases")


if __name__ == "__main__":
    main()
