# Rules and Licences

**Five ingredients are on the table, and the model could be finished by the evening. Two of them would ruin everything.**

![two of them are enough to stop everything](docs/images/five-ingredients.svg)

You can download a great deal: pictures, texts, whole models. But not everything that you can take may be used. Every ingredient has a label, and a single one can stop the whole dish.

A small company wants to build a plant doctor. A program reads the labels of all its ingredients, says what does not go together, and what still has to be done. Then you see that the same model needs quite different care, depending on what it decides about.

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
| **licence** | what the author allows others to do |
| **attribution** | naming the author |
| **copyleft** | whatever comes out of it has to be passed on under the same terms |
| **personal data** | everything that says something about a certain person |
| **risk level** | the more a program can do to people, the more it has to prove |
| **model card** | the label for your own model |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to check n ingredients | O(n) | O(n) | O(n) |
| Effort to replace an ingredient | before the training: nothing | a new training | the finished product has to be withdrawn |
| Space | O(n) | O(n) | O(n) |

This is a strongly simplified picture, and not legal advice. The real text of a licence counts, laws differ from country to country, and they change. For a real product, ask somebody who does this for a living.

## The code

From [label.py](label.py):

```python
def check(plan: Plan) -> Verdict:
    """Goes through all the ingredients. A single one can stop the whole dish."""
    v = Verdict()
    for p in plan.parts:
        if p.people == "without asking":
            v.stop.append(f"{p.name}: contains people who have never been asked")
        if not p.allows:
            v.stop.append(f"{p.name}: no label, so nothing is allowed. Ask the author.")
            continue
        if plan.sold and SELL not in p.allows:
            v.stop.append(f"{p.name}: must not be sold")
        if CHANGE not in p.allows and p.what != "program":
            v.stop.append(f"{p.name}: must not be changed, and training is a change")
        if plan.closed and SAME in p.allows:
            v.stop.append(f"{p.name}: what comes out has to stay free, but the plan is secret")
        if plan.large and SMALL in p.allows:
            v.stop.append(f"{p.name}: large companies need a contract of their own")
        if p.people == "with consent":
            v.do.append(f"{p.name}: use it only for what the people have agreed to, and delete whoever wants to be deleted")
        if NAME in p.allows:
            v.do.append(f"{p.name}: name {p.author or 'the author'}")
    v.do += duties(plan.about)[1]
    if plan_is_forbidden(plan):
        v.stop.append("this must not be built at all, whatever the labels say")
    return v
```

```python
def duties(about: str) -> tuple[str, list[str]]:
    for level, (things, do) in LEVELS.items():
        if about in things:
            return level, do
    return "low", []
```

```python
def without(plan: Plan, name: str, instead: Part | None = None) -> Plan:
    """The same plan, with one ingredient left out or replaced."""
    return Plan(plan.name, [p for p in plan.parts if p.name != name] + ([instead] if instead else []), plan.sold, plan.closed, plan.large, plan.about)
```

```python
def card(plan: Plan) -> list[str]:
    """The label for our own model, so that the next one who uses it does not have to guess."""
    v = check(plan)
    return [
        f"name: {plan.name}",
        f"made from: {', '.join(p.name for p in plan.parts)}",
        f"thanks to: {', '.join(sorted({p.author for p in plan.parts if p.author}))}",
        f"for: {plan.about}",
        f"level: {duties(plan.about)[0]}",
        f"to be done: {len(v.do)} things",
    ]
```

```python
@dataclass
class Part:
    name: str
    kind: str
    what: str = "data"  # data, model or program
    people: str = ""  # what is in it about people: nothing, "with consent", or "without asking"
    author: str = ""

    @property
    def allows(self) -> set[str]:
        return KINDS[self.kind]
```

```python
@dataclass
class Plan:
    name: str
    parts: list[Part]
    sold: bool = True
    closed: bool = True  # does it stay secret how it was made?
    large: bool = False
    about: str = "other"  # what the program decides about
```

| File | What is in it |
| --- | --- |
| [label.py](label.py) | What may be built, with whose data and models? A program reads the labels of all the ingredients, and says what they allow together. |
| [demo.py](demo.py) | Follows a small company that wants to build a plant doctor, and first reads the labels. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_label.py](test_label.py) | Tests of the reading of labels. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Thinking that what is on the internet is free | Without a label, all rights stay with the author |
| Looking at the labels at the very end | What has once been trained in cannot simply be taken out again |
| Believing that open means: without conditions | Many open models have conditions of their own. Read them. |

## When to use it, and when not

- **Yes:** Before you download the first picture, and again before you give something to others
- **No:** As a replacement for a lawyer, or for asking people themselves

## Try it yourself

1. A picture has no licence at all. May you train with it?

   <details><summary>Answer</summary>

   No, not on the strength of that. No label means that nothing has been allowed. Ask the author.

   </details>

2. You add an encyclopedia that is free and has to stay free. What changes?

   <details><summary>Answer</summary>

   What comes out has to be passed on under the same terms. If your plan is secret, that does not go together.

   </details>

3. Why does medicine have more duties than a help desk?

   <details><summary>Answer</summary>

   Because a mistake can do much greater harm to people there.

   </details>

## Sources

- The European AI Act and the General Data Protection Regulation; the licences of Creative Commons; Mitchell and others, *Model Cards for Model Reporting*, 2019.

---

Trust and safety. [All projects](../../index.md)
