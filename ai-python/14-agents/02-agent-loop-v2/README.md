# The Agent Loop

**Six chairs and a folding table, what does that cost? A real model finds it out by itself, step by step, and with a wrong turning or two.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![one helpful sentence, and it finds its way back](docs/images/a-longer-way.svg)

The loop is the same as in the version by hand: think, act, look at the result. But now, a real language model does the thinking. It works in a small shop, knows nothing about the articles, and has four tools.

You see that it likes to talk about what it is going to do, and how a small form gets it to act. You see it take wrong turnings and find its way back. And you see where it fails.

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
| **ReAct** | think and act in turns, one after the other |
| **structured output** | a form that the model has to fill in |
| **trajectory** | the whole way from the question to the answer, step by step |
| **recovery** | making a mistake, reading what was wrong, and doing it differently |
| **step limit** | how many rounds are allowed |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model for a task with s steps | O(s) | O(s) | as many as the limit allows |
| Words to read in all | O(s) | O(s²), the whole story is read every time | O(s²) |
| Space | O(s) | O(s) | O(s) |

The model is a small open one on a laptop, and what it says is kept in the file answers.json. Large models take fewer wrong turnings, but the loop around them looks just the same.

## The code

From [clerk.py](clerk.py):

```python
def find(word: str) -> str:
    """Finds articles by a word such as lamp, and gives their numbers."""
    hits = [f"{k} {v[0]}" for k, v in SHOP.items() if word.lower().rstrip("s") in v[0]]
    return ", ".join(hits) or f"nothing found for {word}, try a single word such as lamp or table"
```

```python
def details(number: str) -> str:
    """Gives the price and the stock of an article. Needs its number, such as A10."""
    if number not in SHOP:
        return f"there is no article {number}. Use find first, to get the number."
    name, price, stock = SHOP[number]
    return f"{name}: {price:g} euros, {stock} in stock"
```

```python
def calculate(task: str) -> str:
    """Calculates something like 3 * 49 + 5"""
    if not re.fullmatch(r"[\d\s.+*/()-]{1,60}", task) or "**" in task:
        return "write it like 3 * 49 + 5"
    try:
        return f"{round(eval(task, {'__builtins__': {}}), 2):g}"  # safe here: only digits and + - * / ( ) get this far
    except SyntaxError, ZeroDivisionError, TypeError:
        return "write it like 3 * 49 + 5"
```

```python
def answer(sentence: str) -> str:
    """Gives the finished answer to the customer, in one short sentence. Use it at the very end."""
    return sentence
```

```python
def only_talks(task: str) -> str | None:
    """Leaves it to the model whether it uses a tool. Returns what it says if it does not use any."""
    m = ask([{"role": "system", "content": RULES}, {"role": "user", "content": task}], 200, tools=CARDS)["message"]
    return None if m.get("tool_calls") else m["content"].strip()
```

```python
def work(task: str, most: int = 12) -> tuple[str, list[tuple[str, str, str, str]]]:
    """The loop. Each round is a form with three fields: a thought, a tool, and what goes into it. So nobody can only talk."""
    talk, log = [{"role": "system", "content": RULES}, {"role": "user", "content": task}], []
    for _ in range(most):
        said = ask(talk, 200, STEP)["message"]["content"]
        try:
            step = json.loads(said)
        except json.JSONDecodeError:
            return "", log
        name, value = step["tool"], step["input"]
        if name == "answer":
            return value, log
        log.append((step["thought"], name, value, TOOLS[name](value)))
        talk += [{"role": "assistant", "content": said}, {"role": "user", "content": f"Result of {name}: {log[-1][3]}"}]
    return "", log
```

```python
def right(answer: str, want: list[str]) -> bool:
    return any(re.search(rf"(?<![\d.]){re.escape(w)}(?![\d])", answer.lower()) for w in want)
```

```python
def exam(most: int = 12) -> tuple[int, float]:
    """How many tasks are solved, and with how many tools on average?"""
    done = [work(t, most) for t, _ in TASKS]
    return sum(right(a, w) for (a, _), (_, w) in zip(done, TASKS, strict=True)), sum(len(log) for _, log in done) / len(done)
```

| File | What is in it |
| --- | --- |
| [clerk.py](clerk.py) | Think, act, look at the result: a real model works in a small shop, and has to find out everything with its tools. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows a real model through its first day in a shop. |
| [test_clerk.py](test_clerk.py) | Tests of the shop. They use the recorded answers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting the model decide whether it acts or only talks | A small model then likes to announce what it is going to do. Give it a form with a field for the tool. |
| Giving an error message that does not help | Use find first, to get the number: this one sentence has saved the day here |
| Too tight a limit | With five rounds, only half of the tasks are solved. Look at how many steps a good solution needs. |

## When to use it, and when not

- **Yes:** If the way to the answer is not known beforehand, and mistakes do no harm
- **No:** If a mistake cannot be undone. Then a person has to look at it before the last step.

## Try it yourself

1. For six chairs and a folding table, eight tools were used. Which were necessary?

   <details><summary>Answer</summary>

   Five: finding both, reading the details of both, and calculating once.

   </details>

2. Why does the model have to write down a thought before each step?

   <details><summary>Answer</summary>

   So that it says to itself what it already knows, and what is still missing.

   </details>

3. Two of eight tasks go wrong. Who would notice this in real life?

   <details><summary>Answer</summary>

   Nobody, unless somebody checks. The wrong answers sound just as friendly.

   </details>

## Sources

- Yao and others, *ReAct: Synergizing Reasoning and Acting in Language Models*, 2022; Yao and others, *τ-bench*, 2024.

## The same, written in another way

- [02-agent-loop-v1](../02-agent-loop-v1): by hand

---

Agents. [All projects](../../index.md)
