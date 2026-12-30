# Structured Answers

**A model likes to chat. A program wants data: company, date, items, total. How do you bring the two together, and who does the sums?**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![do not ask a poet to do your taxes](docs/images/send-it-back.svg)

Models write sentences, but programs need data in fixed places. With a form that the model has to fill in, every answer can be read by a program. But readable does not yet mean right.

Here, a small real model reads twelve invoices. You give it a form, check what can be checked, and find out what the model should do, and what is better left to the program.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **JSON** | a simple way of writing data, which every program can read |
| **schema** | the form: which fields there are, and of which kind |
| **constrained decoding** | the model can only write what fits into the form |
| **validation** | checking whether the data can be right |
| **repair loop** | sending an answer back, together with the reason |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls for one invoice | one | one | three, if it is sent back |
| Time to check i items | O(i) | O(i) | O(i) |
| Space | O(i) | O(i) | O(i) |

The answers really come from a small open model on a laptop. They are kept in the file answers.json, so the project also runs without it. The invoices are made up.

## The code

From [model.py](model.py):

```python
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
```

From [invoice.py](invoice.py):

```python
def request(text: str) -> list[dict]:
    return [
        {
            "role": "user",
            "content": "Turn this invoice into JSON with company, date (as YYYY-MM-DD), items (name, pieces, price of a single piece) and total.\n\n"
            + text,
        }
    ]
```

```python
def plain(text: str) -> str:
    """Just asks nicely for data."""
    return ask(request(text), 300)
```

```python
def in_a_form(text: str) -> str:
    """The model can only write what fits into the form."""
    return ask(request(text), 300, FORM)
```

```python
def faults(answer: str) -> list[str]:
    """Checks what a program can check: is it JSON, is everything there, is the date a date, and does the sum add up?"""
    try:
        d = json.loads(answer)
    except json.JSONDecodeError:
        return ["this is not pure JSON"]
    if not isinstance(d, dict) or set(FORM["required"]) - set(d):
        return ["something is missing"]
    out = [] if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d["date"])) else [f"the date {d['date']} is not in the form YYYY-MM-DD"]
    try:
        added = sum(i["pieces"] * i["price"] for i in d["items"])
    except KeyError, TypeError:
        return [*out, "an item is incomplete"]
    return out + (
        [f"the items add up to {added:g}, but the total is {d['total']:g}. The price has to be that of a single piece"]
        if abs(added - d["total"]) > 0.005
        else []
    )
```

```python
def with_a_check(text: str, tries: int = 3) -> tuple[str, list[list[str]]]:
    """If something is wrong, the model gets its own answer back, together with the reason."""
    talk, history = request(text), []
    for _ in range(tries):
        answer = ask(talk, 300, FORM)
        history.append(faults(answer))
        if not history[-1]:
            break
        talk = [*talk, {"role": "assistant", "content": answer}, {"role": "user", "content": f"Please correct this: {'; '.join(history[-1])}."}]
    return answer, history
```

```python
def both_readings(answer: str) -> str:
    """A price can be meant for one piece, or for all of them. The program tries both. If only the second one adds up, it divides."""
    d = json.loads(answer)
    if faults(answer) and abs(sum(i["price"] for i in d["items"]) - d["total"]) < 0.005 and all(i["pieces"] for i in d["items"]):
        for i in d["items"]:
            i["price"] = i["price"] / i["pieces"]
    return json.dumps(d)
```

```python
def right(answer: str, truth: tuple) -> bool:
    """Compares with what a person has read off."""
    if faults(answer):
        return False
    d, (company, date, items, total) = json.loads(answer), truth
    got = sorted((i["pieces"], round(i["price"], 2)) for i in d["items"])
    named = all(any(n in i["name"].lower() for i in d["items"]) for n, _, _ in items)
    return (
        company.lower() in d["company"].lower()
        and d["date"] == date
        and got == sorted((p, round(c, 2)) for _, p, c in items)
        and named
        and d["total"] == total
    )
```

| File | What is in it |
| --- | --- |
| [invoice.py](invoice.py) | An invoice turned into clean data: ask for a form, check it, and send it back if something does not add up. |
| [model.py](model.py) | Asks a small model at home, and keeps its answers on a tape, so that everything also runs without it. LIVE=1 asks it again. |
| [demo.py](demo.py) | Follows an invoice on its way from a letter to clean data. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_invoice.py](test_invoice.py) | Tests of the invoices. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing the data because they look tidy | A form guarantees the shape, and not the truth |
| Letting the model do the sums | It reads well, and calculates badly. A program does it exactly, and for free. |
| Sending it back until every check is satisfied | Then the model bends the data until they fit, even if the invoice itself is wrong |

## When to use it, and when not

- **Yes:** Invoices, applications, reports: whenever text has to become a table
- **No:** If all documents look the same, and are already data: then read them directly

## Try it yourself

1. 6 cups cost 48 euros together. What does the program get if it takes 48 as the price of one cup?

   <details><summary>Answer</summary>

   288 euros for the cups alone.

   </details>

2. How does the program find out which reading is meant?

   <details><summary>Answer</summary>

   It tries both. Only one of them adds up to the total.

   </details>

3. The check finds a fault, and nothing helps. What do you do?

   <details><summary>Answer</summary>

   Show the invoice to a person. Perhaps it is wrong itself.

   </details>

## Sources

- Willard and Louf, *Efficient Guided Generation for Large Language Models*, 2023; Huang and others, *Large Language Models Cannot Self-Correct Reasoning Yet*, 2023.

---

Building with models. [All projects](../../index.md)
