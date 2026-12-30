# Calling a Model

**Your program asks a language model something, and gets an answer. Whether the model lives on your own computer or far away makes hardly any difference.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![the program remembers, and not the model](docs/images/it-remembers-nothing.svg)

From here on, you no longer build models, but build with them. The first step is to ask one from a program: with a small letter that is sent to an address, and an answer that comes back.

You write one program that works with a model at home, and with a paid service just the same. You also see why a model forgets everything, how it is given rules, and how adventurous it may be.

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
| **API** | the agreed way in which programs talk to each other |
| **system message** | the rules, which stand before the conversation |
| **temperature** | how adventurous the choice of words may be |
| **token** | a piece of a word: this is what length and price are counted in |
| **API key** | the secret that shows a paid service who is asking |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for r pieces read and w pieces written | O(r + w) | O(r + w) | O(r + w), and waiting if the service is busy |
| Pieces read in a chat with n messages | O(n) | O(n²), all together | O(n²) |
| Space for the chat | O(n) | O(n) | O(n) |

The answers were really given by a small open model, on a laptop with 8 GB of memory. They are kept in the file answers.json, so the project also runs without any model. The way to a paid service is tested with a small stand-in, and not with a real one.

## The code

From [model.py](model.py):

```python
def paid_service() -> dict:
    """The same three things for a paid service. The key comes from the environment, and never stands in the program."""
    return {"address": os.environ["MODEL_ADDRESS"], "name": os.environ["MODEL_NAME"], "key": os.environ["MODEL_KEY"]}
```

```python
class Model:
    """Knows an address, a name and a key. Nothing else in the program has to know which model is behind it."""

    def __init__(self, address: str, name: str, key: str = "", tape: Path | None = TAPE) -> None:
        self.address, self.name, self.key, self.tape = address, name, key, tape
        self.known = json.loads(tape.read_text()) if tape and tape.exists() else {}
        self.live = os.environ.get("LIVE") == "1"

    def ask(self, talk: list[dict], most: int = 120, chance: float = 0, seed: int = 1) -> dict:
        """Sends the whole conversation, and gets the next message. `most` limits the length, and `chance` says how adventurous it may be."""
        body = {"model": self.name, "messages": talk, "max_tokens": most, "temperature": chance, "seed": seed, "reasoning_effort": "none"}
        mark = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:16]
        if mark not in self.known or self.live:
            self.known[mark] = self.send(body)
            if self.tape:
                self.tape.write_text(json.dumps(self.known, indent=1, ensure_ascii=False))
        return self.known[mark]

    def send(self, body: dict, tries: int = 3) -> dict:
        """The way over the wire. A service that is busy is asked again; a mistake of our own is not."""
        head = {"Content-Type": "application/json"} | ({"Authorization": f"Bearer {self.key}"} if self.key else {})
        for left in reversed(range(tries)):
            try:
                with urllib.request.urlopen(urllib.request.Request(f"{self.address}/chat/completions", json.dumps(body).encode(), head), timeout=120) as r:
                    a = json.load(r)
                return {"text": a["choices"][0]["message"]["content"].strip(), "end": a["choices"][0]["finish_reason"],
                        "read": a["usage"]["prompt_tokens"], "wrote": a["usage"]["completion_tokens"]}
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 503) or not left:
                    raise RuntimeError(f"the service says {e.code}") from e
            except urllib.error.URLError as e:
                raise RuntimeError("nobody answers at this address. Is the program with the model running?") from e
        raise AssertionError
```

```python
def ask(self, talk: list[dict], most: int = 120, chance: float = 0, seed: int = 1) -> dict:
    """Sends the whole conversation, and gets the next message. `most` limits the length, and `chance` says how adventurous it may be."""
    body = {"model": self.name, "messages": talk, "max_tokens": most, "temperature": chance, "seed": seed, "reasoning_effort": "none"}
    mark = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:16]
    if mark not in self.known or self.live:
        self.known[mark] = self.send(body)
        if self.tape:
            self.tape.write_text(json.dumps(self.known, indent=1, ensure_ascii=False))
    return self.known[mark]
```

```python
def send(self, body: dict, tries: int = 3) -> dict:
    """The way over the wire. A service that is busy is asked again; a mistake of our own is not."""
    head = {"Content-Type": "application/json"} | ({"Authorization": f"Bearer {self.key}"} if self.key else {})
    for left in reversed(range(tries)):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"{self.address}/chat/completions", json.dumps(body).encode(), head), timeout=120) as r:
                a = json.load(r)
            return {"text": a["choices"][0]["message"]["content"].strip(), "end": a["choices"][0]["finish_reason"],
                    "read": a["usage"]["prompt_tokens"], "wrote": a["usage"]["completion_tokens"]}
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or not left:
                raise RuntimeError(f"the service says {e.code}") from e
        except urllib.error.URLError as e:
            raise RuntimeError("nobody answers at this address. Is the program with the model running?") from e
    raise AssertionError
```

```python
def say(who: str, what: str) -> dict:
    return {"role": who, "content": what}
```

```python
class Chat:
    """The model forgets everything after each answer. So the chat remembers, and sends everything along each time."""

    def __init__(self, model: Model, rules: str) -> None:
        self.model, self.talk, self.read = model, [say("system", rules)], []

    def __call__(self, text: str) -> str:
        self.talk.append(say("user", text))
        a = self.model.ask(self.talk)
        self.talk.append(say("assistant", a["text"]))
        self.read.append(a["read"])
        return a["text"]
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | One small program for every model that understands the usual way of asking: at home, or from a paid service. |
| [demo.py](demo.py) | Follows a question to a real language model, and its answer back. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_model.py](test_model.py) | Tests of the wire, with a small service of our own that needs no model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Writing the key into the program | Sooner or later, it ends up on the internet, and others use it at your expense. It belongs in the environment. |
| Expecting that the model remembers | It only knows what is in this one message. Send the conversation along. |
| Asking again and again after every mistake | If the service is busy, that is right. If your own question is wrong, it stays wrong. |

## When to use it, and when not

- **Yes:** Whenever a program has to deal with language: reading, sorting, writing, translating
- **No:** If a simple rule is enough. It is quicker, costs nothing, and is always the same.

## Try it yourself

1. The third question in a chat reads 101 pieces, and the first one only 38. Why?

   <details><summary>Answer</summary>

   All the earlier questions and answers are sent along each time.

   </details>

2. You set the adventurousness to zero. What do you get for the same question?

   <details><summary>Answer</summary>

   The same answer again, at least on the same computer.

   </details>

3. An answer ends in the middle of a sentence. What happened?

   <details><summary>Answer</summary>

   It reached the largest length that you allowed.

   </details>

## Sources

- The documentation of Ollama about its interface; Holtzman and others, *The Curious Case of Neural Text Degeneration*, 2019.

---

Building with models. [All projects](../../index.md)
