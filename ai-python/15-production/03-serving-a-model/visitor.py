"""Starts the service on this computer, and asks it questions over the net, as a web page or a telephone would."""

import json
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import uvicorn
from service import build


class Running:
    """The service in the background, on a free port that only this computer can reach."""

    def __init__(self, file: Path) -> None:
        self.server = uvicorn.Server(uvicorn.Config(build(file), host="127.0.0.1", port=0, log_level="error"))
        self.thread = threading.Thread(target=self.server.run, daemon=True)

    def __enter__(self) -> Running:
        self.thread.start()
        while not self.server.started:
            time.sleep(0.01)
        self.address = f"http://127.0.0.1:{self.server.servers[0].sockets[0].getsockname()[1]}"
        return self

    def __exit__(self, *_) -> None:
        self.server.should_exit = True
        self.thread.join(10)

    def ask(self, path: str, body: dict | None = None) -> tuple[int, dict]:
        """Sends a question, and returns the number of the state, and the answer."""
        data = None if body is None else json.dumps(body).encode()
        q = urllib.request.Request(self.address + path, data, {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(q, timeout=20) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)


def complaint(answer: dict) -> str:
    """The first thing that was wrong, in one line."""
    d = answer["detail"]
    return d if isinstance(d, str) else f"{d[0]['loc'][-1]}: {d[0]['msg']}"
