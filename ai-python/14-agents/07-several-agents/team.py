"""A writer, a checker and a coordinator. Each has only one task, and the coordinator says when it is good enough."""

import json
import re

from model import ask, text

JOBS = [
    {"what": "a street party", "facts": ["Saturday", "4 o'clock", "Mill Lane", "cake"], "wish": "everybody brings a cake"},
    {"what": "a flea market", "facts": ["Sunday", "9 o'clock", "school yard", "5 euros"], "wish": "a table costs 5 euros"},
    {"what": "a choir evening", "facts": ["Friday", "7 o'clock", "old church", "free"], "wish": "it is free"},
    {"what": "a bicycle tour", "facts": ["Sunday", "10 o'clock", "town hall", "helmet"], "wish": "everybody needs a helmet"},
    {"what": "a reading night", "facts": ["Thursday", "8 o'clock", "library", "blanket"], "wish": "bring a blanket"},
    {"what": "a repair day", "facts": ["Saturday", "11 o'clock", "fire station", "tools"], "wish": "we have the tools"},
]
MOST = 30  # words, because it has to fit on a small poster


def order(job: dict) -> str:
    day, time, place, _ = job["facts"]
    return f"{job['what']}, on {day} at {time}, {place}, {job['wish']}"


def writer(job: dict, before: str = "", complaint: str = "", simple: bool = False) -> str:
    """Only writes. It gets the task, and from the second time on also its last draft and the complaint."""
    task = f"Write one short, plain sentence that announces {order(job)}." if simple else f"Write a poster for {order(job)}. Say why people should come."
    talk = [
        {"role": "system", "content": "You write friendly posters. Answer with the text of the poster only."},
        {"role": "user", "content": task},
    ]
    if before:
        talk += [
            {"role": "assistant", "content": before},
            {"role": "user", "content": f"This is not finished yet: {complaint}. Please write it again."},
        ]
    return " ".join(re.sub(r"\[.*?\]|[^\w\s.,:;!?'’()/-]", " ", ask(talk, 150)["message"]["content"]).split())        # without stars and little pictures


def checker(job: dict, draft: str) -> str:
    """Only checks, and never writes. It knows the rules of the printer, and counts what can be counted. Returns a complaint, or nothing."""
    wrong = [f"the word {f} has to be in it" for f in job["facts"] if f.lower().split()[0] not in draft.lower()]
    n = len(re.findall(r"[\w'’]+", draft))
    if n > MOST:
        wrong.append(f"it has {n} words, but only {MOST} fit on it, so leave something out")
    if "!" in draft:
        wrong.append("no exclamation marks are allowed")
    return "; ".join(wrong)


def checks_itself(job: dict, draft: str) -> bool:
    """For comparison: the model is asked whether its own work is good."""
    form = {"type": "object", "properties": {"verdict": {"enum": ["ready to print", "not ready"]}}, "required": ["verdict"]}
    task = f"Task: a poster for {order(job)}. At most {MOST} words, and no exclamation marks.\nPoster: {draft}\nDoes it keep to all the rules?"
    return json.loads(text(task, "", 20, form))["verdict"] == "ready to print"


def coordinator(job: dict, most: int = 5) -> list[tuple[str, str]]:
    """Hands the draft back and forth. If the writer goes round in circles, it takes the old draft away, and asks for something simpler."""
    log, draft, complaint = [], "", ""
    for _ in range(most):
        new = writer(job, draft, complaint)
        if new == draft:
            new = writer(job, simple=True)
        draft, complaint = new, checker(job, new)
        log.append((draft, complaint))
        if not complaint:
            break
    return log


def finished(most: int) -> int:
    """How many posters are ready to print, if there are so many rounds at most?"""
    return sum(not coordinator(j, most)[-1][1] for j in JOBS)
