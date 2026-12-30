"""A help desk that only says what is written down, and quotes its source."""

import math
import re
from collections import Counter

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
ASKED = [("where is the key", "Arrival"), ("when can we arrive", "Arrival"), ("a room stays cold", "Heating"),
         ("where is the internet password", "Internet"), ("the connection is lost", "Internet"), ("which bin is for glass", "Rubbish"),
         ("when are the bins emptied", "Rubbish"),
         ("where are the pots", "Kitchen"), ("may i leave the oven alone", "Kitchen"), ("where is the grill", "Garden"),
         ("may dogs run in the garden", "Garden"),
         ("do we have to strip the beds", "Departure")]
FOREIGN = ["where is the nearest doctor", "is there a swimming pool", "how much is the deposit", "where can i park the car", "is there a cot for the baby",
           "which bus goes to the beach", "when does the supermarket open", "can we borrow bicycles"]
SMALL = set("a an and are at can do does for from have how i if in into is it my of on or the there to we what when where which who you your".split())


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z]+", text.lower()) if w not in SMALL]


class Desk:
    """Looks for the sentence that covers most of the question. If too little is covered, it says so."""

    def __init__(self, house: dict[str, str], least: float = 0.5) -> None:
        self.house, self.least = dict(house), least
        self.lines = [(page, s) for page, text in house.items() for s in re.split(r"(?<=\.) ", text)]
        seen = Counter(w for page, s in self.lines for w in set(words(page + " " + s)))
        self.rare = {w: math.log(1 + len(self.lines) / n) for w, n in seen.items()}
        self.unknown = math.log(1 + len(self.lines))                                  # a word that is nowhere to be found is very telling

    def covers(self, question: str, page: str, sentence: str) -> float:
        """What share of the question is found in this sentence, or at least in its heading?"""
        asked, there = set(words(question)), set(words(page + " " + sentence))
        total = sum(self.rare.get(w, self.unknown) for w in asked)
        return sum(self.rare[w] for w in asked & there) / total if total else 0

    def find(self, question: str) -> tuple[float, str, str]:
        return max(((self.covers(question, p, s), p, s) for p, s in self.lines), key=lambda t: t[0])

    def answer(self, question: str) -> dict:
        sure, page, sentence = self.find(question)
        return {"text": sentence, "source": page, "sure": sure} if sure >= self.least else {"text": "that is not in my papers", "source": None, "sure": sure}


def really_there(answer: dict, house: dict[str, str]) -> bool:
    """The most important check: does the quotation stand in the source, word for word?"""
    return answer["source"] in house and answer["text"] in house[answer["source"]]


def grade(desk: Desk) -> tuple[int, int, int]:
    """Right answers, wrong answers to questions that could be answered, and inventions where nothing is written."""
    got = [(desk.answer(q)["source"], page) for q, page in ASKED]
    return sum(a == b for a, b in got), sum(a not in (b, None) for a, b in got), sum(desk.answer(q)["source"] is not None for q in FOREIGN)
