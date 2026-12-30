"""Asks a small model at home, and keeps its answers on a tape, so that everything also runs without it. LIVE=1 asks it again."""

import hashlib
import json
import os
import urllib.request
from pathlib import Path

NAME, ADDRESS, TAPE = "qwen3:1.7b", "http://127.0.0.1:11434/api/chat", Path(__file__).parent / "answers.json"
known: dict[str, str] = json.loads(TAPE.read_text()) if TAPE.exists() else {}


def ask(talk: list[dict], most: int = 200, form: dict | None = None) -> str:
    """The next message in a conversation. With `form`, the model can only write what fits into this form."""
    body = {"model": NAME, "messages": talk, "stream": False, "think": False, "options": {"temperature": 0, "seed": 1, "num_ctx": 2048, "num_predict": most}}
    if form:
        body["format"] = form
    mark = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:16]
    if mark not in known or os.environ.get("LIVE") == "1":
        with urllib.request.urlopen(urllib.request.Request(ADDRESS, json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=120) as r:
            known[mark] = json.load(r)["message"]["content"].strip()
        TAPE.write_text(json.dumps(known, indent=1, ensure_ascii=False))
    return known[mark]
