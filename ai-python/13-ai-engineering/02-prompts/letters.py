"""The same question, asked badly and well: letters to a shop are to be sorted into four trays."""

from collections.abc import Callable

from model import ask

TRAYS = ["complaint", "question", "praise", "order"]
LETTERS = [
    ("The lamp arrived broken.", "complaint"),
    ("Do you also sell bulbs?", "question"),
    ("What a lovely shop, thank you!", "praise"),
    ("Please send me two blue cups.", "order"),
    ("I have been waiting for three weeks now.", "complaint"),
    ("When do you open on Saturdays?", "question"),
    ("My mother was so happy with the vase.", "praise"),
    ("I would like to have the red chair.", "order"),
    ("Great, now the second cup is broken, too.", "complaint"),
    ("Is the table made of real wood?", "question"),
    ("I will certainly come back.", "praise"),
    ("One more of the green ones, please.", "order"),
    ("Nobody answers the telephone.", "complaint"),
    ("Could you tell me how to clean the rug?", "question"),
    ("The parcel was here the very next day, wonderful.", "praise"),
    ("Three candles to the same address as last time.", "order"),
    ("The colour is quite different from the photo.", "complaint"),
    ("How much does the delivery to Norway cost?", "question"),
    ("Your staff were so patient with me.", "praise"),
    ("I will take the large mirror.", "order"),
    ("Is this what you call careful packing?", "complaint"),
    ("Can I return a lamp without the box?", "question"),
    ("I have never slept so well as in these sheets.", "praise"),
    ("Put me down for a set of the white plates.", "order"),
]


def bad(letter: str) -> list[dict]:
    """In a hurry: nobody would know what is wanted."""
    return [{"role": "user", "content": f"What is this? {letter}"}]


def clear(letter: str) -> list[dict]:
    """Says what is to be done, which answers are possible, and what the answer should look like."""
    return [
        {
            "role": "user",
            "content": f"Sort this letter to a shop. Answer with exactly one word: complaint, question, praise or order.\n\nLetter: {letter}",
        }
    ]


def explained(letter: str) -> list[dict]:
    """Also says what each word means, as one would tell a new colleague."""
    rules = (
        "You sort letters to a shop. Answer with exactly one word.\ncomplaint: something went wrong, even if it is put as a question or sounds friendly\n"
        "question: the customer wants to know something\npraise: the customer is happy\norder: the customer wants to buy something"
    )
    return [{"role": "system", "content": rules}, {"role": "user", "content": letter}]


def with_examples(letter: str) -> list[dict]:
    """And shows how it is done, with four letters that are not in the test."""
    shown = [
        ("Wonderful, the wrong size again.", "complaint"),
        ("Are the cups safe for the dishwasher?", "question"),
        ("The best shop in town.", "praise"),
        ("Two of the small baskets for me.", "order"),
    ]
    talk = explained(letter)[:1]
    for text, tray in shown:
        talk += [{"role": "user", "content": text}, {"role": "assistant", "content": tray}]
    return [*talk, {"role": "user", "content": letter}]


WAYS: dict[str, Callable[[str], list[dict]]] = {"in a hurry": bad, "clear": clear, "explained": explained, "with examples": with_examples}


def tray(answer: str) -> str | None:
    """Can a program do anything with this answer? Only if it is exactly one of the four words."""
    word = answer.strip().strip(".").lower()
    return word if word in TRAYS else None


def exam(way: Callable[[str], list[dict]]) -> tuple[int, int, list[tuple[str, str]]]:
    """How many answers can be used, how many are right, and which letters went wrong?"""
    got = [(letter, tray(ask(way(letter), 40)), right) for letter, right in LETTERS]
    return sum(g is not None for _, g, _ in got), sum(g == r for _, g, r in got), [(letter, g) for letter, g, r in got if g != r]


def words(way: Callable[[str], list[dict]]) -> int:
    """How much has to be read for one letter?"""
    return sum(len(m["content"].split()) for m in way(LETTERS[0][0]))
