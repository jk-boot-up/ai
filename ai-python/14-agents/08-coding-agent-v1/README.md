# The Coding Agent

**A mechanic who understands nothing turns one screw after the other. And repairs four out of five programs, because the tests tell the truth.**

![change, test, and look at the result](docs/images/try-and-test-again.svg)

Agents that write programs are among the most useful ones. Why does it work so well there? Because a program can be tested. The agent finds out at once whether it was right.

Here, you build the loop without any language model: run the tests, change something small, run them again. It is blind, and still successful. And you see what happens if there are too few tests.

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
| **test** | a small question to the program, with the right answer next to it |
| **coding agent** | writes a program, tests it, and improves it until it works |
| **feedback** | what comes back from the world, here the complaints of the tests |
| **mutation** | a small change to a program |
| **sandbox** | a place where a program cannot do any harm |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Attempts, with c possible changes | 1 | c / 2, if one change is enough | O(c²), with two changes |
| Time for one attempt with t tests | O(1), if the first one fails | O(t) | O(t) |
| Space | O(c) | O(c) | O(c) |

## The code

From [mechanic.py](mechanic.py):

```python
def run(code: str, call: str, most: int = 2000) -> object:
    """Runs a program with a counter in each loop, so that it cannot go on for ever."""
    tree = ast.parse(code)
    for n in ast.walk(tree):
        if isinstance(n, ast.While | ast.For):
            n.body.insert(0, ast.parse("_tick()").body[0])
    left = [most]

    def tick() -> None:
        left[0] -= 1
        if left[0] < 0:
            raise TooLong("it never ends")

    space = {"_tick": tick}
    exec(compile(ast.fix_missing_locations(tree), "program", "exec"), space)  # only for the small programs in this file, never for strange ones
    return eval(call, space)
```

```python
def test(code: str, tests: list[tuple[str, object]]) -> list[str]:
    """Runs all the tests, and says for each failure what came out and what should have."""
    failed = []
    for call, want in tests:
        try:
            got = run(code, call)
            if got != want:
                failed.append(f"{call} gives {got}, but should give {want}")
        except Exception as e:
            failed.append(f"{call} breaks: {e}")
    return failed
```

```python
def changes(code: str) -> Iterator[tuple[str, str]]:
    """Every program that differs from this one in a single small thing."""
    tree = ast.parse(code)
    nodes = list(ast.walk(tree))
    for i, n in enumerate(nodes):
        options = []
        if isinstance(n, ast.Compare):
            options = [("ops", [c()], f"line {n.lineno}: {ast.unparse(n)} becomes ") for c in COMPARE if c is not type(n.ops[0])]
        elif isinstance(n, ast.AugAssign | ast.BinOp):
            options = [("op", c(), f"line {n.lineno}: {ast.unparse(n)} becomes ") for c in SUMS if c is not type(n.op)]
        elif isinstance(n, ast.Constant) and isinstance(n.value, int):
            options = [("value", n.value + d, f"line {n.lineno}: {n.value} becomes ") for d in (-1, 1)]
        for field, value, text in options:
            other = copy.deepcopy(tree)
            m = list(ast.walk(other))[i]
            setattr(m, field, value)
            yield ast.unparse(other) + "\n", text + ast.unparse(m)
```

```python
def repair(code: str, tests: list[tuple[str, object]], depth: int = 2) -> tuple[str | None, list[str], int]:
    """First tries every single change, then two at once. The tests alone decide. Returns the program, what was changed, and how many were tried."""
    level, tried, seen = [(code, [])], 0, {code}
    for _ in range(depth):
        following = []
        for old, log in level:
            for new, what in changes(old):
                if new in seen:
                    continue
                seen.add(new)
                tried += 1
                if not test(new, tests):
                    return new, [*log, what], tried
                following.append((new, [*log, what]))
        level = following
    return None, [], tried
```

| File | What is in it |
| --- | --- |
| [mechanic.py](mechanic.py) | Repairing a small program until its tests pass, by hand: try one small change after the other, and let the tests decide. |
| [demo.py](demo.py) | Follows a mechanic who knows nothing about programs, but has good tests. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_mechanic.py](test_mechanic.py) | Tests of the mechanic. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trusting tests that are too thin | The agent does what the tests demand, and nothing else. Write tests for the edges as well. |
| Letting a strange program run without a limit | It can run for ever, or delete something. Give it a limit and a room of its own. |
| Changing the tests so that they pass | Then everything is green, and still broken. An agent must not touch the tests. |

## When to use it, and when not

- **Yes:** Whenever a machine can check whether a result is right
- **No:** If nobody can say what is right. Then the agent has nothing to go by.

## Try it yourself

1. Why is the program with the initials not repaired?

   <details><summary>Answer</summary>

   A part is missing in it. By turning single screws, nothing new comes into being.

   </details>

2. With one test only, what did the mechanic turn a price limit of 50 euros into?

   <details><summary>Answer</summary>

   It charged nothing up to 50 euros, and the test was content.

   </details>

3. How many attempts are there with two changes, if 20 single ones are possible?

   <details><summary>Answer</summary>

   Up to about 400.

   </details>

## Sources

- Le Goues and others, *GenProg: A Generic Method for Automatic Software Repair*, 2012; Jimenez and others, *SWE-bench*, 2023.

## The same, written in another way

- [08-coding-agent-v2](../08-coding-agent-v2): with the usual library

---

Agents. [All projects](../../index.md)
