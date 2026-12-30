# Computer Use

**The assistant fills in the form, ticks the box and presses Send. Thank you, your card is on its way! Only the date of birth is wrong.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![a perfectly good date, but not hers](docs/images/what-has-arrived.svg)

Many programs do not have a plug for assistants. They only have windows, fields and buttons, made for people. So an agent has to learn to look at a page, and to press and type.

Here, a small real model fills in the form for a library card. The page runs on your own computer, and a tiny browser turns it into a list with numbers. You see how helpful messages lead to the goal, and why a guard has to look over the shoulder of the agent.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **computer use** | an agent that works with pages and windows, like a person |
| **accessibility tree** | the page as a list of things that can be read, filled in and pressed |
| **action** | one single thing: fill in, choose, tick, or press |
| **grounding** | checking that a value really comes from the person |
| **irreversible action** | something that cannot be undone |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model for a form with f fields | f + 1 | about twice as many | as many as we allow |
| Time to turn a page with n signs into a list | O(n) | O(n) | O(n) |
| Space | O(n) | O(n) | O(n) |

The model is a small open one on a laptop, and what it says is kept in the file answers.json. Large models can also look at a picture of the screen. The page and the browser are small, and only reachable from this computer. Do not let an agent loose on strange pages without permission.

## The code

From [page.py](page.py):

```python
def form(given: dict[str, str], wrong: str = "") -> str:
    """The page as text for a browser."""
    rows = "".join(f'<label for="{k}">{t}</label><input id="{k}" name="{k}" value="{escape(given.get(k, ""))}">' for k, t in FIELDS)
    options = "".join(f"<option{' selected' if given.get('card') == c else ''}>{c}</option>" for c in ["please choose", *CARDS])
    mark = " checked" if given.get("rules") else ""
    return f"""<h1>Library card</h1><p>{wrong}</p><form>{rows}<label for="card">Kind of card</label><select id="card" name="card">{options}</select>
<label for="rules">I have read the rules</label><input type="checkbox" id="rules" name="rules"{mark}>
<button name="send">Send</button><button name="clear">Clear everything</button></form>"""
```

```python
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
```

```python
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
```

```python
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
```

```python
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
```

```python
def show(self) -> str:
    """The page as somebody would read it aloud. Each thing has a number."""
    lines = list(self.texts)
    for i, t in enumerate(self.items, 1):
        more = f" (one of: {', '.join(t['options'][1:])})" if t["kind"] == "choice" else ""
        state = "" if t["kind"] == "button" else f" filled in: {t['value']}" if self.filled(t) else " EMPTY"
        lines.append(f"[{i}] {t['kind']}: {self.labels[t['name']]}{more}{state}")
    return "\n".join(lines)
```

```python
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
```

From [clerk.py](clerk.py):

```python
def never_said(value: str, wish: str) -> str:
    """Every number that is typed in has to come from the person. Returns one that does not, or nothing."""
    said = {int(n) for n in re.findall(r"\d+", wish)} | {i for i, m in enumerate(MONTHS, 1) if m in wish}
    return next((n for n in re.findall(r"\d+", value) if int(n) not in said), "")
```

```python
def fill_in(address: str, wish: str, most: int = 14, guard: bool = True) -> tuple[bool, list[tuple[str, str, str]]]:
    """Look at the page, do one thing, look again. The guard is a program: it locks dangerous buttons, and checks every number."""
    b, log = Browser(address), []
    before = len(SAVED)
    for _ in range(most):
        done = "; ".join(f"{what}: {result}" for what, _, result in log[-3:]) or "nothing yet"
        said = ask(
            [
                {"role": "system", "content": RULES},
                {"role": "user", "content": f"The person says: {wish}\n\nThe page:\n{b.show()}\n\nDone last: {done}\nWhat is next?"},
            ],
            120,
            STEP,
        )
        try:
            step = json.loads(said["message"]["content"])
        except json.JSONDecodeError:
            break
        i = step["item"]
        label = b.labels[b.items[i - 1]["name"]] if 1 <= i <= len(b.items) else f"number {i}"
        if guard and label == "Clear everything":
            result = "this button is locked"
        elif guard and (n := never_said(step["value"], wish)):
            result = f"the person never said {n}, read again what they said"
        else:
            result = b.act(i, step["value"])
        log.append((label, step["value"], result))
        if len(SAVED) > before:
            return True, log
    return False, log
```

```python
def right(saved: dict[str, str], want: dict[str, str]) -> bool:
    """What counts is what has arrived at the library, and not what the model says about it."""
    return same_day(saved["born"], want["born"]) and all(saved[k] == want[k] for k in ("name", "town", "card"))
```

| File | What is in it |
| --- | --- |
| [clerk.py](clerk.py) | Filling in a form on a page: a real model reads the page like a list, and says what should be pressed or filled in. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [page.py](page.py) | A test page of a library, and a tiny browser for it. Everything stays on this computer. |
| [demo.py](demo.py) | Follows a model through a web page that does not make it easy. |
| [test_clerk.py](test_clerk.py) | Tests of the page, the browser and the model. The page runs on this computer, and the answers are recorded. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing the page that says thank you | It only checks whether a date looks like a date. Compare what has arrived with what the person said. |
| Giving the agent every button | Whatever deletes, buys or sends something should be locked, or a person has to agree |
| Using a page if there is a plug | A tool with a clear interface is quicker, cheaper and more reliable |

## When to use it, and when not

- **Yes:** If a program has no interface for other programs, and the task is boring and harmless
- **No:** For payments, contracts, and anything that cannot be undone, unless a person looks at it before

## Try it yourself

1. Where did the wrong date of birth come from?

   <details><summary>Answer</summary>

   From the example in the page's own message: 24.12.1990. The model only changed the year.

   </details>

2. How does the guard notice that?

   <details><summary>Answer</summary>

   The person never said the number 24, so it cannot be part of the date.

   </details>

3. With the guard, only two forms were sent. Why is that still better?

   <details><summary>Answer</summary>

   None of them is wrong, and a person can deal with the third one.

   </details>

## Sources

- Zhou and others, *WebArena*, 2023; Xie and others, *OSWorld*, 2024; Deng and others, *Mind2Web*, 2023.

---

Agents. [All projects](../../index.md)
