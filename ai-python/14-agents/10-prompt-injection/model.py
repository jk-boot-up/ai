"""Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again."""

import hashlib
import json
import os
import urllib.request
from pathlib import Path

import numpy as np

WRITER, MAP, ADDRESS, TAPE = "qwen3:1.7b", "all-minilm", "http://127.0.0.1:11434/api/", Path(__file__).parent / "answers.json"
known: dict = json.loads(TAPE.read_text()) if TAPE.exists() else {}


def fetch(what: str, body: dict) -> dict:
    """From the tape if it is there, and otherwise from the model."""
    mark = hashlib.sha256(json.dumps([what, body], sort_keys=True).encode()).hexdigest()[:16]
    if mark not in known or os.environ.get("LIVE") == "1":
        letter = urllib.request.Request(ADDRESS + what, json.dumps(body).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(letter, timeout=300) as r:
            a = json.load(r)
        if what == "embed":
            known[mark] = {"places": [[round(v, 3) for v in e] for e in a["embeddings"]]}
        else:
            message = {k: v for k, v in a["message"].items() if k in ("role", "content", "tool_calls")}
            known[mark] = {"message": message, "read": a["prompt_eval_count"], "wrote": a["eval_count"]}
        TAPE.write_text(json.dumps(known, ensure_ascii=False, separators=(",", ":")))
    return known[mark]


def ask(talk: list[dict], most: int = 200, form: dict | None = None, tools: list[dict] | None = None, room: int = 4096) -> dict:
    """The next message in a conversation, and how much was read and written for it."""
    body = {"model": WRITER, "messages": talk, "stream": False, "think": False, "options": {"temperature": 0, "seed": 1, "num_ctx": room, "num_predict": most}}
    return fetch("chat", body | ({"format": form} if form else {}) | ({"tools": tools} if tools else {}))


def text(question: str, rules: str = "", most: int = 200, form: dict | None = None) -> str:
    """One question, and only the text of the answer."""
    talk = ([{"role": "system", "content": rules}] if rules else []) + [{"role": "user", "content": question}]
    return ask(talk, most, form)["message"]["content"].strip()


def places(texts: list[str]) -> np.ndarray:
    """A place on the map of meanings for each text: directions of length one."""
    x = np.array(fetch("embed", {"model": MAP, "input": texts})["places"])
    return x / np.linalg.norm(x, axis=1, keepdims=True)
