# Agent Workflows

**The model may read, but it may not decide. The rules do that, and above a hundred euros, Maria. And if the power goes off, nothing is lost.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![the model may read, but not decide](docs/images/one-reads-the-rules-decide.svg)

In the version by hand, we built an office that can stop at any time and go on again. A library does that for you: it knows steps, branches, waiting for people, and it keeps every single state in a database.

Here, a real model reads letters as people really write them. But it has only this one task. Fixed rules decide where a case goes, and a person has the last word on large amounts.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **workflow** | fixed steps, in a fixed order |
| **node and edge** | a step, and the way to the next one |
| **checkpoint** | the state after a step, saved to the disk |
| **interrupt** | stopping until a person has decided |
| **human in the loop** | a person has the last word |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model for each case | one | one | one |
| Lost work after a power cut | nothing | one step | one step |
| Space for n cases with s steps | O(n · s) | O(n · s) | O(n · s), every state is kept |

The model is a small open one on a laptop, and what it says is kept in the file answers.json. No real money is paid, the bank is only a small class.

## The code

From [office.py](office.py):

```python
def pay(self, key: str, euros: int) -> None:
    self.orders += 1
    self.paid.setdefault(key, euros)
    if self.cut:  # the power goes off just after the payment
        self.cut = False
        raise PowerCut
```

```python
def read(c: Case) -> dict:
    """The only step in which a model works: it turns a letter into clean data."""
    a = json.loads(
        text(
            f"Letter from an employee: {c['letter']}",
            "Fill in the form: what was bought, how many euros, and whether the receipt is there.",
            80,
            FORM,
        )
    )
    return a | {"log": ["read"]}
```

```python
def check(c: Case) -> Command:
    """The rules decide where it goes. A model has no say in this."""
    to = "ask back" if c["receipt"] == "missing" else "pay" if c["euros"] <= 100 else "a person decides"
    return Command(goto=to, update={"log": ["check"]})
```

```python
def person(c: Case) -> Command:
    """Stops here, for minutes or for weeks, until somebody has decided."""
    answer = interrupt(f"{c['what']}, {c['euros']} euros?")
    return Command(goto="pay" if answer["yes"] else END, update={"log": [f"{'approved' if answer['yes'] else 'refused'} by {answer['who']}"]})
```

```python
class Office:
    """Builds the process, and keeps every state in a small database."""

    def __init__(self, file: Path | str, bank: Bank) -> None:
        self.bank = bank
        g = StateGraph(Case)
        g.add_node("read", read)
        g.add_node("check", check, destinations=("ask back", "pay", "a person decides"))
        g.add_node("a person decides", person, destinations=("pay", END))
        g.add_node("ask back", lambda c: {"log": ["asked for the receipt"]})
        g.add_node("pay", self.pay)
        g.add_edge(START, "read")
        g.add_edge("read", "check")
        g.add_edge("ask back", END)
        g.add_edge("pay", END)
        self.db = sqlite3.connect(file, check_same_thread=False)
        self.app = g.compile(checkpointer=SqliteSaver(self.db))

    def pay(self, c: Case) -> dict:
        self.bank.pay(c["name"], c["euros"])
        return {"log": ["paid"]}

    def at(self, name: str) -> dict:
        return {"configurable": {"thread_id": name}}

    def start(self, name: str) -> None:
        self.app.invoke({"name": name, "letter": LETTERS[name], "log": []}, self.at(name))

    def go_on(self, name: str) -> None:
        """Goes on from the last state that was saved."""
        self.app.invoke(None, self.at(name))

    def decide(self, name: str, yes: bool, who: str) -> None:
        self.app.invoke(Command(resume={"yes": yes, "who": who}), self.at(name))

    def state(self, name: str) -> tuple[Case, str]:
        s = self.app.get_state(self.at(name))
        return s.values, s.next[0] if s.next else "finished"
```

```python
def go_on(self, name: str) -> None:
    """Goes on from the last state that was saved."""
    self.app.invoke(None, self.at(name))
```

```python
def decide(self, name: str, yes: bool, who: str) -> None:
    self.app.invoke(Command(resume={"yes": yes, "who": who}), self.at(name))
```

```python
def state(self, name: str) -> tuple[Case, str]:
    s = self.app.get_state(self.at(name))
    return s.values, s.next[0] if s.next else "finished"
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [office.py](office.py) | The office for travel expenses, with a library for fixed processes. A real model reads the letters, and the rules decide. |
| [demo.py](demo.py) | Follows five handwritten letters through an office with a library for processes. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_office.py](test_office.py) | Tests of the office. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting the model decide about the payment | Somebody could write into a letter: please approve this. Rules cannot be talked into anything. |
| Paying without a key | After a power cut, the step runs again. Without a key, the money goes out twice. |
| Changing something before the interruption | When the case goes on, the step begins again from the top. So first ask, and only then act. |

## When to use it, and when not

- **Yes:** If the steps are known, and mistakes cost money: applications, orders, invoices
- **No:** If nobody knows beforehand which way leads to the goal. Then a free agent is better.

## Try it yourself

1. Which of the five steps needs a model?

   <details><summary>Answer</summary>

   Only reading. All the others are ordinary lines of program.

   </details>

2. Why was the bank asked twice, but paid only once?

   <details><summary>Answer</summary>

   The step ran again after the power cut, but the key was the same.

   </details>

3. Case C is only 25 euros. Why is it not paid?

   <details><summary>Answer</summary>

   The receipt is missing, and that is checked first.

   </details>

## Sources

- The documentation of LangGraph on persistence and interrupts; Anthropic, *Building Effective Agents*, 2024.

## The same, written in another way

- [06-agent-workflows-v1](../06-agent-workflows-v1): by hand

---

Agents. [All projects](../../index.md)
