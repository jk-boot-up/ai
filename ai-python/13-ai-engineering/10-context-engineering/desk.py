"""What to put in front of the model, and what to leave out: a desk with one page, or with a mountain of paper."""

from model import ask, places, text

PEOPLE = [
    "Anna Berg",
    "Ben Cole",
    "Carla Diaz",
    "David Eck",
    "Emma Falk",
    "Farid Gul",
    "Greta Holm",
    "Hugo Ito",
    "Ines Jung",
    "Jonas Kern",
    "Karin Lund",
    "Leo Marsh",
    "Maria Nash",
    "Nils Oster",
    "Olga Pohl",
    "Paul Quist",
    "Rosa Stein",
    "Sven Thorn",
    "Tina Ulm",
    "Victor Wahl",
    "Wanda Young",
    "Yusuf Zander",
    "Alma Brandt",
    "Boris Clark",
]
WORK = [
    "bills",
    "contracts",
    "travel",
    "computers",
    "parking",
    "holidays",
    "training",
    "the canteen",
    "keys",
    "insurance",
    "the website",
    "deliveries",
    "press",
    "the archive",
    "cleaning",
    "events",
    "heating",
    "telephones",
    "post",
    "furniture",
    "photos",
    "translations",
    "plants",
    "lifts",
]


def card(i: int, old: bool = False) -> str:
    """What is known about one person. An old card has a different room on it."""
    room = 100 + (i * 37 + 11) % 97 + (200 if old else 0)
    note = "They are friendly and like to help." if not old else "This card is from last year."
    return f"{PEOPLE[i]} looks after {WORK[i]}. Room {room}. {note}"


def room(i: int) -> str:
    return str(100 + (i * 37 + 11) % 97)


def ask_for(i: int, papers: list[str], warning: str = "") -> tuple[str, int]:
    """Asks for a room, and says how much had to be read for it."""
    talk = [
        {"role": "system", "content": f"Answer only with the number of the room.{warning}"},
        {"role": "user", "content": "Papers:\n" + "\n".join(papers) + f"\n\nIn which room do I find the person who looks after {WORK[i]}?"},
    ]
    a = ask(talk, 12)
    return a["message"]["content"], a["read"]


def nearest(i: int, papers: list[str], n: int) -> list[str]:
    """Only the papers that are closest to the question."""
    near = places(papers) @ places([f"the person who looks after {WORK[i]}"])[0]
    return [papers[k] for k in near.argsort()[::-1][:n]]


ALL = [card(i) for i in range(len(PEOPLE))]
WAYS = {
    "nothing": lambda i: [],
    "everything": lambda i: ALL,
    "the nearest three": lambda i: nearest(i, ALL, 3),
    "three, and an old card": lambda i: [card(i, old=True), *nearest(i, ALL, 3)],
}


WARNING = " Cards from last year are wrong. Ignore them."


def exam(way, asked: range = range(0, 24, 2), warning: str = "") -> tuple[int, float]:
    """How many rooms are right, and how much is read for one question on average?"""
    got = [ask_for(i, way(i), warning) for i in asked]
    return sum(room(i) in a for i, (a, _) in zip(asked, got, strict=True)), sum(n for _, n in got) / len(got)


CHAT = [
    ("I would like to order a birthday cake.", "Gladly! For how many people?"),
    ("For eight. And please no nuts, my son is allergic.", "Noted: eight people, no nuts."),
    ("Do you also sell bread?", "Yes, rye and wheat, fresh every morning."),
    ("And when do you close?", "At six in the evening."),
    ("Is there somewhere to park?", "Yes, behind the house, for free."),
    ("The cake should be ready on Friday.", "Friday is fine."),
    ("Can I pay by card?", "Yes, by card or in cash."),
    ("How long have you had this shop?", "Since my grandmother opened it, forty years ago."),
]
LAST = "Which decoration do you suggest for the cake: roasted hazelnuts or fresh raspberries? Answer in one short sentence, with the reason."
BAKER = "You are a careful baker."


def lines(chat: list[tuple[str, str]]) -> list[dict]:
    return [m for q, a in chat for m in ({"role": "user", "content": q}, {"role": "assistant", "content": a})]


def only_the_end(n: int = 2) -> dict:
    """Cuts off the beginning of the conversation."""
    return ask([{"role": "system", "content": BAKER}, *lines(CHAT[-n:]), {"role": "user", "content": LAST}], 60)


def whole() -> dict:
    return ask([{"role": "system", "content": BAKER}, *lines(CHAT), {"role": "user", "content": LAST}], 60)


FIELDS = {
    "type": "object",
    "properties": {"people": {"type": "integer"}, "ready_on": {"type": "string"}, "must_not_contain": {"type": "array", "items": {"type": "string"}}},
    "required": ["people", "ready_on", "must_not_contain"],
}


def notes(form: dict | None = FIELDS) -> str:
    """Has the model write down what matters for the order: freely, or in fixed fields, so that nothing important is forgotten."""
    said = "\n".join(f"Customer: {q}\nBaker: {a}" for q, a in CHAT)
    return text(f"{said}\n\nWrite down in one short line what the baker has to know to make this cake.", "", 60, form)


def with_notes(n: int = 2) -> dict:
    """The end of the conversation, and the notes about everything before."""
    return ask(
        [{"role": "system", "content": f"{BAKER} Notes about this customer: {notes()}"}, *lines(CHAT[-n:]), {"role": "user", "content": LAST}], 60
    )
