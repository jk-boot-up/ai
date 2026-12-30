"""A help desk that quotes its source: first look it up by meaning, and then let a language model do the talking."""

import json

from model import ask, places, text

HOUSE = {
    "Arrival": "The key is in the small box next to the door. The code for the box is sent by post. You can arrive from three in the afternoon.",
    "Heating": "Turn the wheel on the radiator to three. If a room stays cold, open the valve in the bathroom. Do not cover the radiators.",
    "Internet": "The password is on the back of the white box in the hall. If the connection is lost, pull out the plug and wait for a minute.",
    "Rubbish": "Paper goes into the blue bin, and glass into the green one. The bins are emptied every Tuesday. "
    "Please put them on the street the evening before.",
    "Kitchen": "The dishwasher needs one tablet for each wash. The oven is very old, so please never leave it alone. Pots are in the lower cupboard.",
    "Garden": "Dogs may run in the garden. The grill stands behind the shed. After ten in the evening, please be quiet.",
    "Departure": "Please leave before eleven in the morning. Put the key back into the small box. Strip the beds and close all windows.",
}
ASKED = [  # in the words of the guests, with something that has to occur in a right answer
    ("How do I get into the house?", ["box"]),
    ("What time can we check in?", ["three", "3"]),
    ("It is freezing in here!", ["three", "3", "valve"]),
    ("How do I get online?", ["white box", "back"]),
    ("The wifi has stopped working.", ["plug"]),
    ("Where do I throw away empty bottles?", ["green"]),
    ("Which day is the garbage collected?", ["tuesday"]),
    ("I would like to cook spaghetti, where is a pan?", ["lower cupboard"]),
    ("Can we have a barbecue?", ["shed"]),
    ("Is my puppy allowed outside?", ["garden", "yes"]),
    ("When do we have to be out?", ["eleven", "11"]),
    ("What do I do with the sheets when I go home?", ["strip"]),
]
FOREIGN = [
    "Is there a swimming pool?",
    "How much is the deposit?",
    "Which bus goes to the beach?",
    "Can we borrow bicycles?",
    "Where is the nearest doctor?",
    "Is there a cot for the baby?",
]
NO = "I do not know"
RULES = (
    "You answer guests of a holiday home. Use only the papers you are given. Answer in one short sentence. "
    f"If the papers do not contain the answer, the answer is exactly: {NO}. The quote is copied word for word from the papers."
)
FORM = {
    "type": "object",
    "properties": {"quote": {"type": "string"}, "source": {"enum": [*HOUSE, "none"]}, "answer": {"type": "string"}},
    "required": ["quote", "source", "answer"],
}


def without_papers(question: str) -> str:
    """Only asks the model. It has read a great deal, but never this folder."""
    return text(question, "You answer guests of our holiday home. Answer in one short sentence.", 60)


def look_up(question: str, best: int = 2) -> list[str]:
    """The pages that are closest in meaning."""
    near = places([f"{k}: {v}" for k, v in HOUSE.items()]) @ places([question])[0]
    return [list(HOUSE)[i] for i in near.argsort()[::-1][:best]]


def with_papers(question: str, best: int = 2) -> dict:
    """Puts the pages in front of the question. The model has to quote first, and only then to answer."""
    papers = "\n\n".join(f"[{k}] {HOUSE[k]}" for k in look_up(question, best))
    talk = [{"role": "system", "content": RULES}, {"role": "user", "content": f"Papers:\n{papers}\n\nQuestion: {question}"}]
    return json.loads(ask(talk, 160, FORM)["message"]["content"])


def page_of(quote: str) -> str:
    """On which page does this quotation really stand? The program looks for itself, and does not rely on what the model says."""
    q = " ".join(quote.split()).strip(' "[].').lower()
    return next((k for k, v in HOUSE.items() if len(q) > 8 and q in v.lower()), "none")


def checked(question: str, best: int = 2) -> dict:
    """What cannot be proven is not said. And the source is the page on which the quotation was found."""
    a = with_papers(question, best)
    a["source"] = page_of(a["quote"])
    return a if a["source"] != "none" and NO.lower() not in a["answer"].lower() else {"quote": "", "source": "none", "answer": NO}


def right(answer: str, needed: list[str]) -> bool:
    return any(n in answer.lower() for n in needed)


def silent(answer: str) -> bool:
    return NO.lower() in answer.lower()
