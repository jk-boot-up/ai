# Tool Use

**The model picks a card, fills it in, and hands it over. With good cards, it is always right. With bad ones, it gropes in the dark.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![the same tools, with different words on them](docs/images/good-cards-and-bad-cards.svg)

By hand, we had to look for a line in the text. Today's models are trained for tools: they get a card for each one, and give back a filled-in form.

Here, you make the cards out of ordinary functions. The model decides by itself whether it needs a tool, and which one. And you find out that the few words on the card decide about everything.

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
| **function calling** | the model fills in a form for a function |
| **schema** | which fields there are, and what may be in them |
| **argument** | what is filled in |
| **type hint** | the note in the program that says whether something is text or a number |
| **tool choice** | the decision which tool is used, or none |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model | one, without a tool | two | as many as we allow |
| To read for each question, with t tools | O(t) | O(t) | O(t), all the cards are read every time |
| Space | O(t) | O(t) | O(t) |

The answers really come from a small open model on a laptop, and are kept in the file answers.json.

## The code

From [toolbox.py](toolbox.py):

```python
def calculate(first: float, sign: str, second: float) -> float:
    """Calculates with two numbers. The sign is one of + - * /"""
    return round({"+": lambda: first + second, "-": lambda: first - second, "*": lambda: first * second, "/": lambda: first / second}[sign](), 2)
```

```python
def weekday(day: str) -> str:
    """Says which day of the week a date is. The date looks like 2031-05-17."""
    return date.fromisoformat(day).strftime("%A")
```

```python
def date_after(day: str, days: int) -> str:
    """Says which date it is some days after a given date. The date looks like 2031-05-17."""
    return (date.fromisoformat(day) + timedelta(days=days)).isoformat()
```

```python
def card(f: Callable, name: str | None = None, about: str | None = None) -> dict:
    """Makes the card for the model out of the function itself: its name, what it does, and what it needs."""
    needs = {k: {"type": KINDS[v]} for k, v in get_type_hints(f).items() if k != "return"}
    inputs = {"type": "object", "properties": needs, "required": list(needs)}
    return {"type": "function", "function": {"name": name or f.__name__, "description": f.__doc__ if about is None else about, "parameters": inputs}}
```

```python
def run(box: dict, name: str, given: dict) -> str:
    """Checks what the model has filled in, and tells it what was wrong."""
    if name not in box:
        return f"there is no tool {name}, only {', '.join(box)}"
    f, c = box[name]
    missing = [k for k in c["function"]["parameters"]["required"] if k not in given]
    if missing:
        return f"missing: {', '.join(missing)}"
    try:
        return str(f(**given))
    except (KeyError, ValueError, TypeError, ZeroDivisionError) as e:
        return f"this does not work: {type(e).__name__} {e}"
```

```python
def talk_to(question: str, box: dict = GOOD, most: int = 4) -> tuple[str, list[tuple[str, dict, str]]]:
    """The whole conversation: question, tool, result, answer."""
    talk, used = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], []
    for _ in range(most):
        m = ask(talk, 120, tools=[c for _, c in box.values()])["message"]
        talk.append(m)
        if not m.get("tool_calls"):
            return m["content"].strip(), used
        for call in m["tool_calls"]:
            name, given = call["function"]["name"], call["function"]["arguments"]
            given = json.loads(given) if isinstance(given, str) else given
            used.append((name, given, run(box, name, given)))
            talk.append({"role": "tool", "tool_name": name, "content": used[-1][2]})
    return "", used
```

```python
def score(box: dict = GOOD) -> tuple[int, int]:
    """How often is the right tool chosen, or rightly none? And how many answers are right?"""
    chosen = right = 0
    for q, want, result in QUESTIONS:
        said, used = talk_to(q, box)
        first = box[used[0][0]][0].__name__ if used and used[0][0] in box else None
        chosen += first == want
        right += want is not None and result.lower() in said.replace(",", "").lower()
    return chosen, right
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [toolbox.py](toolbox.py) | Ready-made tool use: functions become cards, the model chooses one and fills it in, and the program checks it and runs it. |
| [demo.py](demo.py) | Follows eleven questions to a model that chooses its tools by the cards. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_toolbox.py](test_toolbox.py) | Tests of the toolbox. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Writing a card in one minute | The model knows nothing but the card. Say what the tool does, when it helps, and what the input looks like. |
| Offering fifty tools at once | All cards are read every time, and similar ones get mixed up |
| Trusting that the form is filled in sensibly | The fields may be right, and the content nonsense. Check it. |

## When to use it, and when not

- **Yes:** Whenever a model is supposed to do something, and not only to talk
- **No:** If the order of the steps is always the same. Then a normal program calls the functions.

## Try it yourself

1. Where does the text on the card come from?

   <details><summary>Answer</summary>

   From the function itself: its name, its description, and its type hints.

   </details>

2. With bad cards, 4 of 11 choices are right. What has changed in the tools?

   <details><summary>Answer</summary>

   Nothing at all. Only the names and the descriptions.

   </details>

3. Why is it good that no tool is used for the opposite of cold?

   <details><summary>Answer</summary>

   It would be of no use, and would cost time and money.

   </details>

## Sources

- Patil and others, *Gorilla: Large Language Model Connected with Massive APIs*, 2023; Qin and others, *ToolLLM*, 2023.

## The same, written in another way

- [01-tool-use-v1](../01-tool-use-v1): by hand

---

Agents. [All projects](../../index.md)
