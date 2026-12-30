"""An invoice turned into clean data: ask for a form, check it, and send it back if something does not add up."""

import json
import re

from model import ask

FORM = {
    "type": "object",
    "properties": {
        "company": {"type": "string"},
        "date": {"type": "string"},
        "items": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"name": {"type": "string"}, "pieces": {"type": "integer"}, "price": {"type": "number"}},
                "required": ["name", "pieces", "price"],
            },
        },
        "total": {"type": "number"},
    },
    "required": ["company", "date", "items", "total"],
}
INVOICES = [
    ("Miller Ltd, 5 May 2026. 3 chairs at 40 euros each. Total 120 euros.", ("Miller Ltd", "2026-05-05", {("chair", 3, 40)}, 120)),
    (
        "Garden World\nInvoice of 12 March 2026\n10 tulips, 2 euros apiece\n1 spade, 18 euros\nTo be paid: 38 euros",
        ("Garden World", "2026-03-12", {("tulip", 10, 2), ("spade", 1, 18)}, 38),
    ),
    (
        "Hello, this is Lee's Bikes. On 1 June 2026 you got two tyres for 25 euros each and a bell for 8. That makes 58 euros.",
        ("Lee's Bikes", "2026-06-01", {("tyre", 2, 25), ("bell", 1, 8)}, 58),
    ),
    (
        "PAPER & CO | 20.02.2026 | pens 5 x 1.50 | folders 4 x 3.00 | TOTAL 19.50",
        ("PAPER & CO", "2026-02-20", {("pen", 5, 1.5), ("folder", 4, 3)}, 19.5),
    ),
    (
        "Dear customer, for the repair of one clock on 9 January 2026 we charge 75 euros. Yours, Old Times Workshop",
        ("Old Times Workshop", "2026-01-09", {("repair", 1, 75)}, 75),
    ),
    (
        "North Bakery, 30 April 2026: 12 rolls at 0.60, 2 loaves at 4.20, 1 cake at 22.00. Sum: 37.60",
        ("North Bakery", "2026-04-30", {("roll", 12, 0.6), ("loa", 2, 4.2), ("cake", 1, 22)}, 37.6),
    ),
    (
        "Sun Hotel. Two nights at 90 euros, breakfast 2 x 12 euros. 14 July 2026. 204 euros in all.",
        ("Sun Hotel", "2026-07-14", {("night", 2, 90), ("breakfast", 2, 12)}, 204),
    ),
    (
        "Blue Books, 3 October 2026. 4 novels for 9 euros each and a map for 7 euros, 43 euros altogether.",
        ("Blue Books", "2026-10-03", {("novel", 4, 9), ("map", 1, 7)}, 43),
    ),
    (
        "Quick Print, 8 August 2026. 200 flyers, 30 euros altogether. 50 posters, 75 euros altogether. Total 105 euros.",
        ("Quick Print", "2026-08-08", {("flyer", 200, 0.15), ("poster", 50, 1.5)}, 105),
    ),
    (
        "Tea House, 17 November 2026: 6 cups 48 euros, 2 pots 50 euros. Total 98 euros.",
        ("Tea House", "2026-11-17", {("cup", 6, 8), ("pot", 2, 25)}, 98),
    ),
    (
        "Green Farm, 2 September 2026. A dozen eggs for 3.60, 3 cheeses for 21 euros. Total 24.60",
        ("Green Farm", "2026-09-02", {("egg", 12, 0.3), ("chees", 3, 7)}, 24.6),
    ),
    (
        "Old Mill, 23 December 2026. 5 bags of flour, 2.40 each, delivery 6 euros. Total 18 euros.",
        ("Old Mill", "2026-12-23", {("flour", 5, 2.4), ("delivery", 1, 6)}, 18),
    ),
]


def request(text: str) -> list[dict]:
    return [
        {
            "role": "user",
            "content": "Turn this invoice into JSON with company, date (as YYYY-MM-DD), items (name, pieces, price of a single piece) and total.\n\n"
            + text,
        }
    ]


def plain(text: str) -> str:
    """Just asks nicely for data."""
    return ask(request(text), 300)


def in_a_form(text: str) -> str:
    """The model can only write what fits into the form."""
    return ask(request(text), 300, FORM)


def faults(answer: str) -> list[str]:
    """Checks what a program can check: is it JSON, is everything there, is the date a date, and does the sum add up?"""
    try:
        d = json.loads(answer)
    except json.JSONDecodeError:
        return ["this is not pure JSON"]
    if not isinstance(d, dict) or set(FORM["required"]) - set(d):
        return ["something is missing"]
    out = [] if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d["date"])) else [f"the date {d['date']} is not in the form YYYY-MM-DD"]
    try:
        added = sum(i["pieces"] * i["price"] for i in d["items"])
    except KeyError, TypeError:
        return [*out, "an item is incomplete"]
    return out + (
        [f"the items add up to {added:g}, but the total is {d['total']:g}. The price has to be that of a single piece"]
        if abs(added - d["total"]) > 0.005
        else []
    )


def with_a_check(text: str, tries: int = 3) -> tuple[str, list[list[str]]]:
    """If something is wrong, the model gets its own answer back, together with the reason."""
    talk, history = request(text), []
    for _ in range(tries):
        answer = ask(talk, 300, FORM)
        history.append(faults(answer))
        if not history[-1]:
            break
        talk = [*talk, {"role": "assistant", "content": answer}, {"role": "user", "content": f"Please correct this: {'; '.join(history[-1])}."}]
    return answer, history


def both_readings(answer: str) -> str:
    """A price can be meant for one piece, or for all of them. The program tries both. If only the second one adds up, it divides."""
    d = json.loads(answer)
    if faults(answer) and abs(sum(i["price"] for i in d["items"]) - d["total"]) < 0.005 and all(i["pieces"] for i in d["items"]):
        for i in d["items"]:
            i["price"] = i["price"] / i["pieces"]
    return json.dumps(d)


def right(answer: str, truth: tuple) -> bool:
    """Compares with what a person has read off."""
    if faults(answer):
        return False
    d, (company, date, items, total) = json.loads(answer), truth
    got = sorted((i["pieces"], round(i["price"], 2)) for i in d["items"])
    named = all(any(n in i["name"].lower() for i in d["items"]) for n, _, _ in items)
    return (
        company.lower() in d["company"].lower()
        and d["date"] == date
        and got == sorted((p, round(c, 2)) for _, p, c in items)
        and named
        and d["total"] == total
    )
