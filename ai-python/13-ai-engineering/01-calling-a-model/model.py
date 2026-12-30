"""One small program for every model that understands the usual way of asking: at home, or from a paid service.

The answers are kept on a tape, the file answers.json. So everything also runs without a model. With LIVE=1, the model is asked again.
"""

import hashlib
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

HOME = {"address": "http://127.0.0.1:11434/v1", "name": "qwen3:1.7b", "key": ""}
TAPE = Path(__file__).parent / "answers.json"


def paid_service() -> dict:
    """The same three things for a paid service. The key comes from the environment, and never stands in the program."""
    return {"address": os.environ["MODEL_ADDRESS"], "name": os.environ["MODEL_NAME"], "key": os.environ["MODEL_KEY"]}


class Model:
    """Knows an address, a name and a key. Nothing else in the program has to know which model is behind it."""

    def __init__(self, address: str, name: str, key: str = "", tape: Path | None = TAPE) -> None:
        self.address, self.name, self.key, self.tape = address, name, key, tape
        self.known = json.loads(tape.read_text()) if tape and tape.exists() else {}
        self.live = os.environ.get("LIVE") == "1"

    def ask(self, talk: list[dict], most: int = 120, chance: float = 0, seed: int = 1) -> dict:
        """Sends the whole conversation, and gets the next message. `most` limits the length, and `chance` says how adventurous it may be."""
        body = {"model": self.name, "messages": talk, "max_tokens": most, "temperature": chance, "seed": seed, "reasoning_effort": "none"}
        mark = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:16]
        if mark not in self.known or self.live:
            self.known[mark] = self.send(body)
            if self.tape:
                self.tape.write_text(json.dumps(self.known, indent=1, ensure_ascii=False))
        return self.known[mark]

    def send(self, body: dict, tries: int = 3) -> dict:
        """The way over the wire. A service that is busy is asked again; a mistake of our own is not."""
        head = {"Content-Type": "application/json"} | ({"Authorization": f"Bearer {self.key}"} if self.key else {})
        for left in reversed(range(tries)):
            try:
                with urllib.request.urlopen(urllib.request.Request(f"{self.address}/chat/completions", json.dumps(body).encode(), head), timeout=120) as r:
                    a = json.load(r)
                return {"text": a["choices"][0]["message"]["content"].strip(), "end": a["choices"][0]["finish_reason"],
                        "read": a["usage"]["prompt_tokens"], "wrote": a["usage"]["completion_tokens"]}
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 503) or not left:
                    raise RuntimeError(f"the service says {e.code}") from e
            except urllib.error.URLError as e:
                raise RuntimeError("nobody answers at this address. Is the program with the model running?") from e
        raise AssertionError


def say(who: str, what: str) -> dict:
    return {"role": who, "content": what}


class Chat:
    """The model forgets everything after each answer. So the chat remembers, and sends everything along each time."""

    def __init__(self, model: Model, rules: str) -> None:
        self.model, self.talk, self.read = model, [say("system", rules)], []

    def __call__(self, text: str) -> str:
        self.talk.append(say("user", text))
        a = self.model.ask(self.talk)
        self.talk.append(say("assistant", a["text"]))
        self.read.append(a["read"])
        return a["text"]
