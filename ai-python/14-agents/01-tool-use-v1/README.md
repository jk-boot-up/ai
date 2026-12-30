# Tool Use

**A language model writes wonderfully, and calculates miserably. So give it a calculator. All it takes is one line of text.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![it says what it needs, and somebody hands it over](docs/images/a-line-for-the-tool.svg)

A language model does not calculate. It writes down what sounds like a result. But it can learn to ask for help: it writes a line, a program reads the line, runs a tool, and writes the result underneath.

Here, you build this by hand, with a calculator and a calendar. You need nothing but text. A small real model does the talking.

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
| **tool** | a function that the model may ask for |
| **tool call** | the line in which it asks for it |
| **tool result** | what comes back, and is put into the conversation |
| **parsing** | finding the call in what the model has written |
| **allow list** | only what is on it is allowed, everything else is refused |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model for one question | one, without a tool | two | as many as we allow |
| Time to find the line in n letters | O(n) | O(n) | O(n) |
| Space for the conversation | O(n) | O(n) | O(n) |

The answers really come from a small open model on a laptop, and are kept in the file answers.json. Large models calculate better on their own, but they, too, are safer with a tool.

## The code

From [desk.py](desk.py):

```python
def calculator(task: str) -> str:
    """Works out plus, minus, times and divided by. Everything else is refused, because the text comes from a model."""

    def value(n: ast.AST) -> float:
        if isinstance(n, ast.Constant) and isinstance(n.value, int | float):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in DO:
            return DO[type(n.op)](value(n.left), value(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -value(n.operand)
        raise ValueError("only numbers and + - * / are allowed")

    try:
        return f"{round(value(ast.parse(task.strip(), mode='eval').body), 2):g}" if len(task) < 100 else "too long"
    except (ValueError, SyntaxError, ZeroDivisionError) as e:
        return f"this does not work: {e if isinstance(e, ValueError) else 'write it like 3 * (4 + 5)'}"
```

```python
def calendar(day: str) -> str:
    """Says which day of the week a date is."""
    try:
        return date.fromisoformat(day.strip()).strftime("%A")
    except ValueError:
        return "this does not work: write the date like 2031-05-17"
```

```python
def alone(question: str) -> str:
    return ask([{"role": "system", "content": "Answer in one short sentence."}, {"role": "user", "content": question}], 60)["message"][
        "content"
    ].strip()
```

```python
def find_call(answer: str) -> tuple[str, str] | None:
    """Is there a line with a tool in what the model has written?"""
    m = re.search(rf"^\W*({'|'.join(TOOLS)}):\s*(.+)$", answer, re.M)
    return (m[1], m[2].strip()) if m else None
```

```python
def with_tools(question: str, most: int = 3) -> tuple[str, list[str]]:
    """Reads what the model writes. If it asks for a tool, runs it, and lets the model go on writing."""
    talk, log = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], []
    for _ in range(most):
        said = ask(talk, 60)["message"]["content"].strip()
        call = find_call(said)
        if not call:
            return said, log
        name, given = call
        log += [f"{name}: {given}", f"RESULT: {TOOLS[name](given)}"]
        talk += [{"role": "assistant", "content": log[-2]}, {"role": "user", "content": log[-1]}]
    return "", log
```

```python
def exam(way) -> list[bool]:
    return [right(way(q), want) for q, want in QUESTIONS]
```

| File | What is in it |
| --- | --- |
| [desk.py](desk.py) | A model that can use a calculator and a calendar. It writes a line, the program reads it, runs the tool, and writes the result underneath. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows ten questions to a model that cannot calculate, and does not know what day it is. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_desk.py](test_desk.py) | Tests of the tools, and of the program that reads the lines. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Running whatever the model writes | Text from a model is like text from a stranger. Allow only what you know. |
| Saying only: error | Say what the line should look like. Then the model gets it right the next time. |
| Letting it go on without a limit | Count the rounds, and stop at some point |

## When to use it, and when not

- **Yes:** For everything that can be looked up or worked out exactly: sums, dates, prices, the weather
- **No:** If a normal program could do it alone. Then you do not need a model for it.

## Try it yourself

1. Who does the calculation, the model or the program?

   <details><summary>Answer</summary>

   The program. The model only writes down what should be calculated.

   </details>

2. Why is the result put into the conversation?

   <details><summary>Answer</summary>

   Because the model only knows what is written there.

   </details>

3. Add a tool that tells the time. What do you have to change?

   <details><summary>Answer</summary>

   One function, one entry in the list, and one line in the rules.

   </details>

## Sources

- Schick and others, *Toolformer: Language Models Can Teach Themselves to Use Tools*, 2023; Yao and others, *ReAct*, 2022.

## The same, written in another way

- [01-tool-use-v2](../01-tool-use-v2): with the usual library

---

Agents. [All projects](../../index.md)
