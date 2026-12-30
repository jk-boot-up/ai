# The Coding Agent

**It reads what the test says, understands it, and writes the program again. That works for four of six patients. With the others, it goes round in circles.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![trying more often is not enough](docs/images/what-the-complaint-is-worth.svg)

Our mechanic by hand turned screws blindly. A language model can read the program and the complaint, and write something new. The loop around it remains: change, test, look at the result.

Here, a small real model repairs six programs. Each attempt runs in a room of its own, with a time limit. You measure what a good complaint is worth, and you see how a model gets stuck.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 10 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **coding agent** | writes a program, tests it, and improves it until it works |
| **test output** | the complaint, with what came out |
| **sandbox** | a room in which a strange program cannot do much harm |
| **timeout** | after this time, it is over |
| **getting stuck** | giving the same answer again and again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model | one | two or three | as many as we allow |
| Words to read in the k-th attempt | O(k) | O(k) | O(k), the whole story every time |
| Space | O(k) | O(k) | O(k) |

The programs really were written by a small open model on a laptop, and are kept in the file answers.json. They are run each time in a separate program with a time limit. For programs by strangers, that is not safe enough: use a container or a virtual machine. Large models repair far more, even in large projects.

## The code

From [mechanic.py](mechanic.py):

```python
def test(code: str, tests: list[str]) -> list[str]:
    """Runs the tests in a program of their own, in an empty folder, and with a time limit. So a mistake cannot do much harm."""
    lines = [code, "import sys"]
    for t in tests:
        call = t.rsplit(" == ", 1)[0].rsplit(" is ", 1)[0]
        lines += [
            "try:",
            f"    if not ({t}):",
            f"        print({t!r}, 'failed, it gave', repr({call}))",
            "except Exception as e:",
            f"    print({t!r}, 'broke:', type(e).__name__, e)",
        ]
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "program.py"
        file.write_text("\n".join(lines))
        try:
            r = subprocess.run([sys.executable, "-I", str(file)], capture_output=True, text=True, timeout=5, cwd=folder)
        except subprocess.TimeoutExpired:
            return ["it never ends"]
    return r.stdout.splitlines() or ([r.stderr.strip().splitlines()[-1]] if r.returncode else [])
```

```python
def cut_out(answer: str) -> str:
    """The program out of the answer, without the talking around it."""
    return (answer.split("```")[1].removeprefix("python").strip("\n") if "```" in answer else answer.strip()) + "\n"
```

```python
def repair(name: str, most: int = 4, show: bool = True) -> tuple[bool, list[tuple[str, list[str]]]]:
    """Write, test, read the complaints, write again. With show=False, the model only hears that something is wrong."""
    code, tests = PROGRAMS[name]
    failed, log = test(code, tests), []
    talk = [{"role": "system", "content": "You repair small Python functions. Answer only with the whole corrected function in a code block."}]
    for _ in range(most):
        complaint = "The tests say:\n" + "\n".join(failed) if show else "Something is wrong with it."
        talk.append({"role": "user", "content": f"```python\n{code}```\n{complaint}\nRepair the function."})
        said = ask(talk, 400)["message"]["content"]
        talk.append({"role": "assistant", "content": said})
        code = cut_out(said)
        failed = test(code, tests)
        log.append((code, failed))
        if not failed:
            return True, log
    return False, log
```

```python
def healed(most: int, show: bool = True) -> int:
    return sum(repair(n, most, show)[0] for n in PROGRAMS)
```

| File | What is in it |
| --- | --- |
| [mechanic.py](mechanic.py) | Repairing small programs until their tests pass: a real model reads the complaints of the tests, and writes the program again. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows six small programs to a mechanic that is a language model. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_mechanic.py](test_mechanic.py) | Tests of the mechanic. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Running what a model has written on your own computer without protection | It could delete something by mistake. Give it an empty room and a time limit. |
| Only saying that something is wrong | Show the test, and what came out. Here, that repaired one more patient. |
| Letting it go on when it repeats itself | The same answer twice is a clear sign. Stop, or try something quite different. |

## When to use it, and when not

- **Yes:** For small, clear repairs with good tests, and for a first draft
- **No:** Without tests, and without a person who reads the change in the end

## Try it yourself

1. How did the model repair the largest number?

   <details><summary>Answer</summary>

   It begins with minus infinity in place of zero, so that negative numbers work as well.

   </details>

2. What was still wrong with the clock after the second attempt?

   <details><summary>Answer</summary>

   It says 2:5 in place of 2:05. The zero in front of the five is missing.

   </details>

3. Why does the model give the same answer four times?

   <details><summary>Answer</summary>

   It always takes the likeliest word, and the complaint has not changed.

   </details>

## Sources

- Jimenez and others, *SWE-bench*, 2023; Yang and others, *SWE-agent*, 2024; Chen and others, *Teaching Large Language Models to Self-Debug*, 2023.

## The same, written in another way

- [08-coding-agent-v1](../08-coding-agent-v1): by hand

---

Agents. [All projects](../../index.md)
