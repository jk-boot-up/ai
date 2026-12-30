"""Follows an invoice on its way from a letter to clean data."""

import json

from invoice import INVOICES, both_readings, faults, in_a_form, plain, right, with_a_check


def main() -> None:
    text, truth = INVOICES[2]
    print("A letter with numbers")
    print(f"  {text}")

    answer = plain(text)
    print("\nAsk nicely")
    print(f"  the answer begins with: {' '.join(answer.split())[:60]}")
    print(f"  a program says: {'; '.join(faults(answer)) or 'fine'}")
    print(f"  usable: {sum(not faults(plain(t)) for t, _ in INVOICES)} of {len(INVOICES)} invoices")

    print("\nGive it a form")
    answer = in_a_form(text)
    print(f"  {json.dumps(json.loads(answer))}")
    clean = sum("this is not pure JSON" not in faults(in_a_form(t)) for t, _ in INVOICES)
    print(f"  pure data: {clean} of {len(INVOICES)}, everything right: {sum(right(in_a_form(t), w) for t, w in INVOICES)} of {len(INVOICES)}")

    print("\nCheck it")
    for t, _ in INVOICES:
        if f := faults(in_a_form(t)):
            print(f"  {t.splitlines()[0][:40]}: {'; '.join(f)}")

    print("\nSend it back")
    done = [(t, w, *with_a_check(t)) for t, w in INVOICES]
    for t, w, a, history in done:
        if len(history) > 1:
            print(f"  {t.splitlines()[0][:40]}: {len(history)} attempts, {'right' if right(a, w) else 'still wrong'}")
    print(f"  everything right: {sum(right(a, w) for _, w, a, _ in done)} of {len(INVOICES)}")

    print("\nLet the program do the sums")
    tea = in_a_form(INVOICES[9][0])
    for name, a in (("the model reads", tea), ("the program divides", both_readings(tea))):
        print(f"  {name + ':':<21} " + ", ".join(f"{i['pieces']} pieces at {i['price']:g}" for i in json.loads(a)["items"]))
    print(f"  everything right: {sum(right(both_readings(in_a_form(t)), w) for t, w in INVOICES)} of {len(INVOICES)}")

    print("\nWhat no check can see")
    for t, w in INVOICES:
        a = both_readings(in_a_form(t))
        if not faults(a) and not right(a, w):
            print(f"  {t[:27]}: every check is passed")
            print(f"  the date in the data: {json.loads(a)['date']}, and on the invoice: {w[1]}")

    print("\nAn invoice that is wrong itself")
    odd = "Miller Ltd, 5 May 2026. 3 chairs at 40 euros each. Total 150 euros."
    a, history = with_a_check(odd)
    d = json.loads(a)
    print(f"  {odd}")
    print(f"  sent back: after {len(history)} attempts, the total is suddenly {d['total']:g}")
    print(f"  only checked: {'; '.join(faults(both_readings(in_a_form(odd)))) or 'no fault found'}")


if __name__ == "__main__":
    main()
