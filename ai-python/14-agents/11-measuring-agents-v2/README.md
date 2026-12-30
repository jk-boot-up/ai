# Did It Reach the Goal?

**Your chair has been sent, says the agent. The referee opens the books, and there, everything is exactly as before.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![one thing has changed, and it is the right one](docs/images/compare-the-books.svg)

We used three simple programs to learn how to measure agents. Now a real language model sits at the order desk of a shop. It can search, cancel orders, and send them to another town.

A referee looks at the books before and after. It does not care what the agent says. You compare four settings, find out what a right result really costs, and see that some tasks are easy for all of them, and one is too difficult for each.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 110 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **end state** | what the world looks like afterwards, and not what was said about it |
| **ablation** | changing one thing at a time, to see what it does |
| **cost per success** | all the costs, divided by the right results |
| **error analysis** | reading the failures one by one |
| **false claim** | it says that something was done, and nothing was done |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model for t tasks and s settings | O(t · s) | O(t · s · rounds) | O(t · s · rounds) |
| Time to compare the books with n orders | O(n) | O(n) | O(n) |
| Tasks needed for a sure judgement | a few dozen | hundreds | thousands, if two settings are nearly equal |

Eight tasks are enough to understand the method, but not to judge a model. Whether six or seven are right may be chance.

## The code

From [referee.py](referee.py):

```python
def use(books: dict, tool: str, given: str) -> str:
    """The tools of the desk. They change the books, and they know the rules of the shop."""
    given = re.sub(r"(?i)^order |[,:]", "", given).strip()  # "order 77, Rome" means the same as "77 Rome"
    if tool == "search":
        hits = {k: v for k, v in books.items() if given == k or len(given) > 2 and given.lower() in v["who"].lower()}
        return (
            "; ".join(f"order {k}: {v['what']} for {v['who']}, to {v['to']}, {v['state']}" for k, v in hits.items()) or f"nothing found for {given}"
        )
    number, _, town = given.partition(" ")
    if number not in books:
        return f"there is no order {number}, use search first"
    if books[number]["state"] == "sent":
        return "not possible, it has already been sent"
    if tool == "send_to" and not town:
        return "the town is missing, write it like 77 Rome"
    books[number] |= {"state": "cancelled"} if tool == "cancel" else {"to": town.removeprefix("to ")}
    return "done"
```

```python
def work(task: str, rules: str, most: int) -> dict:
    """Lets the agent do one task with its own copy of the books, and writes down everything."""
    books, talk = copy.deepcopy(BOOKS), [{"role": "system", "content": rules}, {"role": "user", "content": task}]
    out = {"books": books, "steps": 0, "pieces": 0, "said": "", "log": []}
    for _ in range(most):
        a = ask(talk, 200, STEP)
        said = a["message"]["content"]
        out["steps"] += 1
        out["pieces"] += a["read"] + 4 * a["wrote"]  # writing costs about four times as much as reading
        try:
            s = json.loads(said)
        except json.JSONDecodeError:
            break
        if s["tool"] == "answer":
            out["said"] = s["input"]
            break
        result = use(books, s["tool"], s["input"].strip())
        out["log"].append(f"{s['tool']} {s['input']} -> {result}")
        talk += [{"role": "assistant", "content": said}, {"role": "user", "content": f"Result: {result}"}]
    return out
```

```python
def verdict(books: dict, want: dict) -> str:
    """Compares the books with what they should look like. Something else that was changed is worse than nothing."""
    goal = {k: v | want.get(k, {}) for k, v in BOOKS.items()}
    if books == goal:
        return "right"
    touched = {k for k in books if books[k] != BOOKS[k]}
    return "harm" if touched - set(want) or any(books[k] != goal[k] for k in touched) else "not done"
```

```python
def table() -> pd.DataFrame:
    """Every setting with every task: one row for each."""
    rows = []
    for name, (rules, most) in SETTINGS.items():
        for i, (task, want) in enumerate(TASKS):
            r = work(task, rules, most)
            rows.append(
                {
                    "setting": name,
                    "task": i,
                    "verdict": verdict(r["books"], want),
                    "steps": r["steps"],
                    "pieces": r["pieces"],
                    "answered": bool(r["said"]),
                }
            )
    return pd.DataFrame(rows)
```

```python
def summary(t: pd.DataFrame) -> pd.DataFrame:
    """What counts: right, harm done, answered, and what a right result costs."""
    g = t.groupby("setting", sort=False)
    s = pd.DataFrame(
        {
            "right": g["verdict"].agg(lambda v: (v == "right").sum()),
            "harm": g["verdict"].agg(lambda v: (v == "harm").sum()),
            "answered": g["answered"].sum(),
            "steps": g["steps"].mean(),
            "pieces": g["pieces"].sum(),
        }
    )
    return s.assign(per_right=s["pieces"] / s["right"])
```

```python
def claims_a_change(said: str) -> bool:
    """Does it say that something has been done? Then the books should show it."""
    done = re.search(r"\b(cancelled|canceled|changed|updated|successfully|have sent)\b", said)
    return bool(done) and not re.search(r"\b(not|cannot|unable|already|no)\b", said)
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [referee.py](referee.py) | Did it reach the goal, and what did it cost? A real model works at an order desk, and the referee compares the books before and after. |
| [demo.py](demo.py) | Follows an agent at an order desk, and a referee who only believes the books. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_referee.py](test_referee.py) | Tests of the referee. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Asking the agent whether it was successful | Open the books. That is the only thing that counts. |
| Only looking at the total | Look task by task. Often, all the failures are of the same kind. |
| Counting a wrong change as if it were nothing | Harm is worse than a task that was not done. Count it separately. |

## When to use it, and when not

- **Yes:** Before you let an agent work on anything real, and after every change
- **No:** Practising with the real books. Give it a copy each time.

## Try it yourself

1. With short rules and 3 rounds, 6 are right, but nobody gets an answer. How is that possible?

   <details><summary>Answer</summary>

   The books are right, but the rounds were used up before the agent could say anything to the customer.

   </details>

2. How is the price of a right result calculated?

   <details><summary>Answer</summary>

   All the pieces that were read and written, even in the failures, divided by the number of right ones.

   </details>

3. Why does each task get its own copy of the books?

   <details><summary>Answer</summary>

   Otherwise, a mistake in the first task would spoil all the others.

   </details>

## Sources

- Yao and others, *tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*, 2024; Kapoor and others, *AI Agents That Matter*, 2024.

## The same, written in another way

- [11-measuring-agents-v1](../11-measuring-agents-v1): by hand

---

Agents. [All projects](../../index.md)
