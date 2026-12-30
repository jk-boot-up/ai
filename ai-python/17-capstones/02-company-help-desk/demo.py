"""Follows a help desk from a pile of papers to a service for the whole company."""

from desk import EXAM, PAPERS, Desk, exam, service
from fastapi.testclient import TestClient


def main() -> None:
    d = Desk()
    print("A pile of papers")
    print(f"  {len(PAPERS)} papers, cut into {len(d.pieces)} pieces of two sentences each, which overlap")

    q = "What does E47 mean?"
    print("\nTwo ways of searching")
    for question in (q, "Somebody has stolen my notebook. What now?"):
        print(f"  {question}")
        for by in (("words",), ("meaning",), ("words", "meaning")):
            title, piece = Desk(by=by).find(question)[0]
            print(f"    by {' and '.join(by)}: [{title}] {piece[:70]}")

    print("\nAn answer with proof")
    for question in (EXAM[1][0], EXAM[4][0]):
        a = d.answer(question)
        print(f"  {question}")
        print(f"    {a['answer']}")
        print(f"    proof, from {a['source']}: {a['proof']}")

    print("\nKnowing when to stop")
    for question in (EXAM[8][0], EXAM[9][0]):
        print(f"  {question}")
        print(f"    {d.answer(question)['answer']}")

    known = sum(p is not None for _, p, _ in EXAM)
    print("\nThe exam")
    print("                         found   right   kept quiet")
    for by in (("words",), ("meaning",), ("words", "meaning")):
        r = exam(Desk(by=by))
        print(f"  by {' and '.join(by):<18}  {r['found']} of {known}  {r['right']} of {known}       {r['quiet']} of {len(EXAM) - known}")

    desk = Desk()
    c = TestClient(service(desk))
    print("\nAt your service")
    for text in ("How expensive may my hotel be?", "how expensive may my hotel be", "?"):
        r = c.post("/ask", json={"text": text})
        print(f"  {text!r}: {r.status_code}, {(r.json()['answer'] + (' (remembered)' if r.json()['remembered'] else '')) if r.status_code == 200 else 'too short, so nobody is bothered with it'}")
    print(f"  the model was asked {desk.calls} time for that")


if __name__ == "__main__":
    main()
