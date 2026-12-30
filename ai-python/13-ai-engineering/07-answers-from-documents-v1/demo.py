"""Follows the guests of a holiday home to a help desk that only believes its papers."""

from desk import ASKED, FOREIGN, HOUSE, Desk, grade, really_there


def main() -> None:
    desk = Desk(HOUSE)
    print("A folder in the hall")
    print(f"  {len(HOUSE)} pages, {len(desk.lines)} sentences, one of the pages is {list(HOUSE)[1]}")

    print("\nFind it and quote it")
    for q in ("where is the internet password", "which bin is for glass"):
        a = desk.answer(q)
        print(f"  {q}: {a['text']} [{a['source']}]")

    print("\nThat is not in my papers")
    for q in FOREIGN[:2]:
        print(f"  {q}: {desk.answer(q)['text']}")

    print("\nHow sure is sure enough")
    print("  at least   right   wrong   invented")
    for least in (0.0, 0.3, 0.5, 0.9):
        right, wrong, made_up = grade(Desk(HOUSE, least))
        print(f"  {least:>8.0%}   {right:>2} of {len(ASKED)}   {wrong:>3}   {made_up} of {len(FOREIGN)}")

    print("\nCheck the quotation")
    a = desk.answer("when are the bins emptied")
    print(f"  {a['text']} [{a['source']}] stands there: {'yes' if really_there(a, HOUSE) else 'no'}")
    b = {**a, "text": a["text"].replace("Tuesday", "Thursday")}
    print(f"  {b['text']} [{b['source']}] stands there: {'yes' if really_there(b, HOUSE) else 'no'}")

    print("\nA new sheet of paper")
    q = "is there a swimming pool"
    new = Desk({**HOUSE, "Pool": "The swimming pool is open from May to September."})
    print(f"  before: {desk.answer(q)['text']}")
    print(f"  after:  {new.answer(q)['text']} [{new.answer(q)['source']}]")


if __name__ == "__main__":
    main()
