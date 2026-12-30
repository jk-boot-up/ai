"""A test page of a library, and a tiny browser for it. Everything stays on this computer."""

import re
import threading
from html import escape
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlencode
from urllib.request import urlopen

SAVED: list[dict[str, str]] = []
FIELDS = [("name", "Full name"), ("born", "Date of birth"), ("town", "Town")]
CARDS = ["child", "adult", "senior"]


def form(given: dict[str, str], wrong: str = "") -> str:
    """The page as text for a browser."""
    rows = "".join(f'<label for="{k}">{t}</label><input id="{k}" name="{k}" value="{escape(given.get(k, ""))}">' for k, t in FIELDS)
    options = "".join(f"<option{' selected' if given.get('card') == c else ''}>{c}</option>" for c in ["please choose", *CARDS])
    mark = " checked" if given.get("rules") else ""
    return f"""<h1>Library card</h1><p>{wrong}</p><form>{rows}<label for="card">Kind of card</label><select id="card" name="card">{options}</select>
<label for="rules">I have read the rules</label><input type="checkbox" id="rules" name="rules"{mark}>
<button name="send">Send</button><button name="clear">Clear everything</button></form>"""


def problem(g: dict[str, str]) -> tuple[str, str]:
    """Looks at what was sent, like every careful page. Returns the field, and what is wrong with it."""
    for k in ("name", "town"):
        if not g.get(k):
            return k, f"The {k} is missing."
    if not re.fullmatch(r"\d{1,2}\.\d{1,2}\.\d{4}", g.get("born", "")):
        return "born", "The date of birth has to look like 24.12.1990."
    if g.get("card") not in CARDS:
        return "card", "Please choose a kind of card."
    return ("", "") if g.get("rules") else ("rules", "Please confirm that you have read the rules.")


class Site(BaseHTTPRequestHandler):
    """Answers the browser. If everything is right, the card is saved."""

    def do_GET(self) -> None:
        g = {k: v[0] for k, v in parse_qs(self.path.partition("?")[2]).items()}
        field, wrong = problem(g) if "send" in g else ("", "")
        if "send" in g and not wrong:
            SAVED.append({k: g[k] for k in ("name", "born", "town", "card")})
            page = "<h1>Thank you</h1><p>Your library card is on its way.</p>"
        else:
            page = form({} if "clear" in g else g | {field: ""}, wrong)  # what was wrong has to be filled in again
        self.send_response(200)
        self.end_headers()
        self.wfile.write(page.encode())

    def log_message(self, *_) -> None:
        return None


class Reader(HTMLParser):
    """Picks out of a page what somebody can read, fill in and press."""

    def __init__(self) -> None:
        super().__init__()
        self.labels, self.items, self.texts, self.at, self.choose = {}, [], [], "", None

    def handle_starttag(self, tag: str, attrs: list) -> None:
        a = dict(attrs)
        self.at = tag if tag in ("h1", "p", "button", "option") else f"label {a.get('for')}" if tag == "label" else ""
        if tag == "input":
            kind = "tick" if a.get("type") == "checkbox" else "text"
            self.items.append({"name": a["name"], "kind": kind, "value": ("yes" if "checked" in a else "") if kind == "tick" else a.get("value", "")})
        if tag == "select":
            self.items.append({"name": a["name"], "kind": "choice", "value": "", "options": []})
        if tag == "option":
            self.choose = "selected" in a
        if tag == "button":
            self.items.append({"name": a["name"], "kind": "button", "value": ""})

    def handle_data(self, data: str) -> None:
        if not data.strip():
            return
        if self.at.startswith("label"):
            self.labels[self.at.split()[1]] = data
        elif self.at == "option":
            self.items[-1]["options"].append(data)
            if self.choose:
                self.items[-1]["value"] = data
        elif self.at == "button":
            self.labels[self.items[-1]["name"]] = data
        elif self.at:
            self.texts.append(data)


class Browser:
    """Opens a page, shows it as a list, and does what it is told: fill in, choose, tick, press."""

    def __init__(self, address: str) -> None:
        self.address = address
        self.open("")

    def open(self, more: str) -> None:
        with urlopen(self.address + more, timeout=10) as r:
            p = Reader()
            p.feed(r.read().decode())
        self.texts, self.items, self.labels = p.texts, p.items, p.labels

    def show(self) -> str:
        """The page as somebody would read it aloud. Each thing has a number."""
        lines = list(self.texts)
        for i, t in enumerate(self.items, 1):
            more = f" (one of: {', '.join(t['options'][1:])})" if t["kind"] == "choice" else ""
            state = "" if t["kind"] == "button" else f" filled in: {t['value']}" if self.filled(t) else " EMPTY"
            lines.append(f"[{i}] {t['kind']}: {self.labels[t['name']]}{more}{state}")
        return "\n".join(lines)

    @staticmethod
    def filled(item: dict) -> bool:
        return item["value"] not in ("", "please choose")

    def act(self, number: int, value: str = "") -> str:
        """Does one thing, and says what came of it."""
        if not 1 <= number <= len(self.items):
            return f"there is no number {number}"
        t = self.items[number - 1]
        if t["kind"] == "button":
            full = {i["name"]: i["value"] for i in self.items if i["kind"] != "button" and i["value"]}
            self.open("?" + urlencode(full | {t["name"]: "1"}))
            return " ".join(self.texts)
        empty = [i for i, x in enumerate(self.items, 1) if x["kind"] != "button" and not self.filled(x)]
        if self.filled(t):
            following = f"number {empty[0]} is still EMPTY" if empty else f"nothing is EMPTY any more, item {len(self.items) - 1} is next"
            return f"already filled in, {following}"
        if t["kind"] == "choice" and value not in t["options"][1:]:
            return f"{value} cannot be chosen, only {', '.join(t['options'][1:])}"
        t["value"] = "yes" if t["kind"] == "tick" else value
        return "done"


def start() -> tuple[ThreadingHTTPServer, str]:
    """Starts the test page. Only this computer can see it."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Site)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}/"
