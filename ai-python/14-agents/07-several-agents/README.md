# Several Agents

**The writer writes, the checker counts, and the writer claims that it is only thirty words now. A good thing that somebody keeps calm.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![it also knows when to stop](docs/images/somebody-keeps-calm.svg)

One person writes, another one looks over it, and a third one makes sure that it gets finished. That has worked in offices for a hundred years. Does it work with language models, too?

Here, a small real model writes posters. A checker knows the rules of the printer. And a coordinator hands the drafts back and forth, and notices when the writer goes round in circles. You will see that it does not take several models, but several roles.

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
| **role** | one task, and nothing else |
| **evaluator-optimizer loop** | one writes, the other one checks, over and over again |
| **orchestrator** | the coordinator, who hands out the work and decides when to stop |
| **handoff** | giving the work to the next one |
| **self-critique** | somebody judges their own work |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the model for one poster | one | three or four | twice the number of rounds |
| Words to read in each round | O(1) | O(1) | O(1), only the last draft is sent along |
| Space | O(r), for r rounds | O(r) | O(r) |

The posters really come from a small open model on a laptop, and are kept in the file answers.json. The checker is an ordinary program here, because it only has to count and compare.

## The code

From [team.py](team.py):

```python
def writer(job: dict, before: str = "", complaint: str = "", simple: bool = False) -> str:
    """Only writes. It gets the task, and from the second time on also its last draft and the complaint."""
    task = f"Write one short, plain sentence that announces {order(job)}." if simple else f"Write a poster for {order(job)}. Say why people should come."
    talk = [
        {"role": "system", "content": "You write friendly posters. Answer with the text of the poster only."},
        {"role": "user", "content": task},
    ]
    if before:
        talk += [
            {"role": "assistant", "content": before},
            {"role": "user", "content": f"This is not finished yet: {complaint}. Please write it again."},
        ]
    return " ".join(re.sub(r"\[.*?\]|[^\w\s.,:;!?'’()/-]", " ", ask(talk, 150)["message"]["content"]).split())        # without stars and little pictures
```

```python
def checker(job: dict, draft: str) -> str:
    """Only checks, and never writes. It knows the rules of the printer, and counts what can be counted. Returns a complaint, or nothing."""
    wrong = [f"the word {f} has to be in it" for f in job["facts"] if f.lower().split()[0] not in draft.lower()]
    n = len(re.findall(r"[\w'’]+", draft))
    if n > MOST:
        wrong.append(f"it has {n} words, but only {MOST} fit on it, so leave something out")
    if "!" in draft:
        wrong.append("no exclamation marks are allowed")
    return "; ".join(wrong)
```

```python
def checks_itself(job: dict, draft: str) -> bool:
    """For comparison: the model is asked whether its own work is good."""
    form = {"type": "object", "properties": {"verdict": {"enum": ["ready to print", "not ready"]}}, "required": ["verdict"]}
    task = f"Task: a poster for {order(job)}. At most {MOST} words, and no exclamation marks.\nPoster: {draft}\nDoes it keep to all the rules?"
    return json.loads(text(task, "", 20, form))["verdict"] == "ready to print"
```

```python
def coordinator(job: dict, most: int = 5) -> list[tuple[str, str]]:
    """Hands the draft back and forth. If the writer goes round in circles, it takes the old draft away, and asks for something simpler."""
    log, draft, complaint = [], "", ""
    for _ in range(most):
        new = writer(job, draft, complaint)
        if new == draft:
            new = writer(job, simple=True)
        draft, complaint = new, checker(job, new)
        log.append((draft, complaint))
        if not complaint:
            break
    return log
```

```python
def finished(most: int) -> int:
    """How many posters are ready to print, if there are so many rounds at most?"""
    return sum(not coordinator(j, most)[-1][1] for j in JOBS)
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [team.py](team.py) | A writer, a checker and a coordinator. Each has only one task, and the coordinator says when it is good enough. |
| [demo.py](demo.py) | Follows posters between a writer, a checker and a coordinator. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_team.py](test_team.py) | Tests of the team. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using three models because it sounds modern | Each of them costs time and money, and can make mistakes. Only add a role if it measurably helps. |
| Letting the writer judge its own work | It says what sounds likely, and not what is true. Here, it even claimed a wrong number of words. |
| No limit | Two polite agents can thank each other for ever. Somebody has to say when it is over. |

## When to use it, and when not

- **Yes:** If the result can be checked more easily than it can be made
- **No:** If one good request does the job just as well. Try that first.

## Try it yourself

1. Why is the checker an ordinary program?

   <details><summary>Answer</summary>

   Counting words and looking for a day is something that a program can do without mistakes, and for nothing.

   </details>

2. How does the coordinator notice that the writer is going round in circles?

   <details><summary>Answer</summary>

   The new draft is the same as the old one.

   </details>

3. Which mistake on the poster of the choir did nobody notice?

   <details><summary>Answer</summary>

   The fifteenth of July. The writer made it up, and the checker does not have a rule for that.

   </details>

## Sources

- Anthropic, *Building Effective Agents*, 2024; Madaan and others, *Self-Refine: Iterative Refinement with Self-Feedback*, 2023; Cemri and others, *Why Do Multi-Agent LLM Systems Fail?*, 2025.

---

Agents. [All projects](../../index.md)
