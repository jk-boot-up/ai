# Agent Workflows

**Not every task needs an assistant that decides everything by itself. Often, fixed steps are better, with a person who has the last word.**

![the rules decide, and not the model](docs/images/who-has-to-wait.svg)

When money is involved, nobody wants to be surprised. So the way is fixed: read, check, pay. A model may help with the reading, but the rules decide, and large sums are approved by a person.

Here, you build such a process. It notes down after each step where it is, survives a power cut, and never pays anything twice. The model that reads the letters is only a stand-in.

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
| **workflow** | fixed steps, in a fixed order |
| **human in the loop** | at an important point, a person decides |
| **checkpoint** | the state is saved after every step |
| **idempotent** | doing it twice has the same effect as doing it once |
| **state machine** | each case is always at exactly one place |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Steps for n letters | O(n) | O(n) | O(n) |
| Work lost after a power cut | none | one step | one step |
| Space | O(n) | O(n) | O(n) |

## The code

From [office.py](office.py):

```python
def read(letter: str) -> dict:
    """Stands in for a model that turns a letter into clean data."""
    return {"for": letter.split(",")[0], "euros": int(re.search(r"(\d+) euros", letter)[1]), "receipt": "lost" not in letter}
```

```python
class Bank:
    """The outside world. What has been paid cannot be taken back."""

    def __init__(self) -> None:
        self.paid: dict[str, int] = {}
        self.orders = 0

    def pay(self, key: str, euros: int) -> None:
        """Each payment has a key. If the same key comes again, nothing happens."""
        self.orders += 1
        self.paid.setdefault(key, euros)
```

```python
def pay(self, key: str, euros: int) -> None:
    """Each payment has a key. If the same key comes again, nothing happens."""
    self.orders += 1
    self.paid.setdefault(key, euros)
```

```python
class Process:
    """Fixed steps, in a fixed order. After each one, the state is saved. The rules decide which way to go, and not the model."""

    def __init__(self, file: Path, bank: Bank, small: int = 100) -> None:
        self.file, self.bank, self.small = file, bank, small
        self.cases: dict[str, dict] = json.loads(file.read_text()) if file.exists() else {}

    def save(self) -> None:
        self.file.write_text(json.dumps(self.cases))

    def new(self, name: str, letter: str) -> None:
        self.cases.setdefault(name, {"letter": letter, "at": "read", "log": []})
        self.save()

    def step(self, name: str, cut: Callable[[str], bool] = lambda at: False) -> None:
        """Does exactly one step. `cut` can switch off the power just before the state is saved."""
        c = self.cases[name]
        at = c["at"]
        if at == "read":
            c["data"], c["at"] = read(c["letter"]), "check"
        elif at == "check":
            c["at"] = "ask back" if not c["data"]["receipt"] else "pay" if c["data"]["euros"] <= self.small else "wait for a person"
        elif at == "pay":
            self.bank.pay(name, c["data"]["euros"])
            c["at"] = "done"
        if cut(at):
            raise PowerCut
        c["log"].append(at)
        self.save()

    def go(self, cut: Callable[[str], bool] = lambda at: False) -> None:
        """Works until every case is finished, or has to wait."""
        for name in self.cases:
            while self.cases[name]["at"] in ("read", "check", "pay"):
                self.step(name, cut)

    def decide(self, name: str, yes: bool, who: str) -> None:
        """Only a person can lead a case out of the waiting room."""
        c = self.cases[name]
        if c["at"] != "wait for a person":
            raise ValueError(f"{name} is not waiting for anybody")
        c["at"] = "pay" if yes else "refused"
        c["log"].append(f"{'approved' if yes else 'refused'} by {who}")
        self.save()

    def where(self) -> dict[str, str]:
        return {n: c["at"] for n, c in self.cases.items()}
```

```python
def step(self, name: str, cut: Callable[[str], bool] = lambda at: False) -> None:
    """Does exactly one step. `cut` can switch off the power just before the state is saved."""
    c = self.cases[name]
    at = c["at"]
    if at == "read":
        c["data"], c["at"] = read(c["letter"]), "check"
    elif at == "check":
        c["at"] = "ask back" if not c["data"]["receipt"] else "pay" if c["data"]["euros"] <= self.small else "wait for a person"
    elif at == "pay":
        self.bank.pay(name, c["data"]["euros"])
        c["at"] = "done"
    if cut(at):
        raise PowerCut
    c["log"].append(at)
    self.save()
```

```python
def go(self, cut: Callable[[str], bool] = lambda at: False) -> None:
    """Works until every case is finished, or has to wait."""
    for name in self.cases:
        while self.cases[name]["at"] in ("read", "check", "pay"):
            self.step(name, cut)
```

```python
def decide(self, name: str, yes: bool, who: str) -> None:
    """Only a person can lead a case out of the waiting room."""
    c = self.cases[name]
    if c["at"] != "wait for a person":
        raise ValueError(f"{name} is not waiting for anybody")
    c["at"] = "pay" if yes else "refused"
    c["log"].append(f"{'approved' if yes else 'refused'} by {who}")
    self.save()
```

```python
def where(self) -> dict[str, str]:
    return {n: c["at"] for n, c in self.cases.items()}
```

| File | What is in it |
| --- | --- |
| [office.py](office.py) | A process with fixed steps and a person who approves: travel expenses in a small office. |
| [demo.py](demo.py) | Follows five letters through a small office, with a power cut in the middle. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_office.py](test_office.py) | Tests of the office. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting the model decide about money | It may read and suggest. The limit belongs in the rules, where nobody can talk it out of it. |
| Paying without a key | After a power cut, nobody knows whether it was paid. Then it is paid twice, or not at all. |
| Having a person approve everything | After the fiftieth click, nobody reads any more. Only ask about what matters. |

## When to use it, and when not

- **Yes:** If the steps are known, and mistakes are expensive: bills, contracts, applications
- **No:** If nobody knows beforehand which steps are needed, such as in research

## Try it yourself

1. The power goes off after the payment, but before the saving. What happens after the restart?

   <details><summary>Answer</summary>

   The payment is ordered again. The bank knows the key, and does nothing.

   </details>

2. Why is the limit of 100 euros in the program, and not in the request to the model?

   <details><summary>Answer</summary>

   A model can be mistaken or persuaded. A comparison in the program cannot.

   </details>

3. What would happen without saving after each step?

   <details><summary>Answer</summary>

   Everything would begin from the start, and every letter would be read and paid for again.

   </details>

## Sources

- Anthropic, *Building Effective Agents*, 2024; Garcia-Molina and Salem, *Sagas*, 1987.

## The same, written in another way

- 06-agent-workflows-v2: with the usual library, not written yet

---

Agents. [All projects](../../index.md)
