# Tool Protocol

**We have six eggs, says the assistant, although it has never seen the kitchen. Then it gets a plug, and says seven. That is true.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![every plug makes it more capable](docs/images/and-the-calendar-as-well.svg)

By hand, we wrote every line that goes back and forth. The official library does all of that. A tool takes three lines now, and any assistant that knows the protocol can use it.

Here, two small servers are running, a kitchen and a family calendar, as if they had been made by different people. A real model gets one plug after the other, and uses both as if they had always belonged together.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 7 seconds and about 80 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **Model Context Protocol, MCP** | the common plug between assistants and tools |
| **server** | offers tools, and is a program of its own |
| **client** | the socket in the assistant |
| **resource** | something to read, without anybody doing anything |
| **transport** | the way the lines travel: through a pipe, or over the net |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to plug in a server with t tools | O(t) | O(t) | O(t) |
| Time for one call | O(1), and what the tool needs | O(1) | as long as the tool takes |
| Space | O(t) | O(t) | O(t), and all the cards are read with each question |

The answers of the model really come from a small open one on a laptop, and are kept in the file answers.json. The two servers really run each time, as separate programs.

## The code

From [home.py](home.py):

```python
class Home:
    """Holds the plugs. It does not know the servers beforehand, and asks each of them what it can do."""

    def __init__(self) -> None:
        self.stack, self.tools, self.cards, self.clients = AsyncExitStack(), {}, [], []

    async def plug_in(self, file: str) -> str:
        """Starts a server as a separate program, says hello, and collects its tools."""
        client = await self.stack.enter_async_context(Client(StdioServerParameters(command=sys.executable, args=[str(HERE / file)])))
        self.clients.append(client)
        for t in (await client.list_tools()).tools:
            self.tools[t.name] = client
            needs = {k: {"type": v["type"]} for k, v in t.input_schema["properties"].items()}
            wants = {"type": "object", "properties": needs, "required": list(needs)}
            self.cards.append({"type": "function", "function": {"name": t.name, "description": t.description, "parameters": wants}})
        return client.server_info.name

    async def use(self, name: str, given: dict) -> str:
        """Hands a call to the server to which the tool belongs."""
        if name not in self.tools:
            return f"there is no tool {name}"
        r = await self.tools[name].call_tool(name, given)
        return " ".join(c.text for c in r.content)

    async def answer(self, question: str, most: int = 4) -> tuple[str, list[str]]:
        """The model and the tools. It makes no difference from which server a tool comes."""
        talk, used = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], []
        for _ in range(most):
            m = ask(talk, 100, tools=self.cards or None)["message"]
            talk.append(m)
            if not m.get("tool_calls"):
                return m["content"].strip(), used
            for call in m["tool_calls"]:
                name, given = call["function"]["name"], call["function"]["arguments"]
                result = await self.use(name, given)
                used.append(f"{name}: {', '.join(map(str, given.values()))} -> {result}")
                talk.append({"role": "tool", "tool_name": name, "content": result})
        return "", used

    async def __aenter__(self) -> Home:
        return self

    async def __aexit__(self, *_) -> None:
        await self.stack.aclose()
```

```python
async def plug_in(self, file: str) -> str:
    """Starts a server as a separate program, says hello, and collects its tools."""
    client = await self.stack.enter_async_context(Client(StdioServerParameters(command=sys.executable, args=[str(HERE / file)])))
    self.clients.append(client)
    for t in (await client.list_tools()).tools:
        self.tools[t.name] = client
        needs = {k: {"type": v["type"]} for k, v in t.input_schema["properties"].items()}
        wants = {"type": "object", "properties": needs, "required": list(needs)}
        self.cards.append({"type": "function", "function": {"name": t.name, "description": t.description, "parameters": wants}})
    return client.server_info.name
```

```python
async def use(self, name: str, given: dict) -> str:
    """Hands a call to the server to which the tool belongs."""
    if name not in self.tools:
        return f"there is no tool {name}"
    r = await self.tools[name].call_tool(name, given)
    return " ".join(c.text for c in r.content)
```

```python
async def answer(self, question: str, most: int = 4) -> tuple[str, list[str]]:
    """The model and the tools. It makes no difference from which server a tool comes."""
    talk, used = [{"role": "system", "content": RULES}, {"role": "user", "content": question}], []
    for _ in range(most):
        m = ask(talk, 100, tools=self.cards or None)["message"]
        talk.append(m)
        if not m.get("tool_calls"):
            return m["content"].strip(), used
        for call in m["tool_calls"]:
            name, given = call["function"]["name"], call["function"]["arguments"]
            result = await self.use(name, given)
            used.append(f"{name}: {', '.join(map(str, given.values()))} -> {result}")
            talk.append({"role": "tool", "tool_name": name, "content": result})
    return "", used
```

```python
async def exam(home: Home) -> int:
    """Right tool, or rightly none, and the right thing in the answer?"""
    n = 0
    for q, tool, want in QUESTIONS:
        said, used = await home.answer(q)
        n += (used[0].split(":")[0] if used else None) == tool and want in said.lower()
    return n
```

| File | What is in it |
| --- | --- |
| [calendar_server.py](calendar_server.py) | A second server, by other people: a family calendar. It knows nothing about the kitchen. |
| [home.py](home.py) | An assistant with sockets: it plugs in as many servers as you like, and a real model uses their tools. |
| [kitchen.py](kitchen.py) | The kitchen again, this time with the official library. It is a program of its own. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows an assistant at home that gets one plug after the other. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_home.py](test_home.py) | Tests of the assistant with sockets. They start the servers, and use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Plugging in every server you can find | A server is a strange program on your computer, and its descriptions are read by your model. Take only what you trust. |
| Ten servers with a hundred tools | The model has to read all the cards each time, and picks the wrong one more often |
| Vague rules for the model | One unclear sentence in the rules, and it only gave empty answers here. Try several wordings. |

## When to use it, and when not

- **Yes:** If a tool should work with several assistants, or an assistant with tools by other people
- **No:** For a single function in your own program. Then you can simply call it.

## Try it yourself

1. How does the assistant know that eggs have to do with the kitchen?

   <details><summary>Answer</summary>

   The model reads it on the card of the tool. The program does not know it.

   </details>

2. What is the difference between a tool and a resource?

   <details><summary>Answer</summary>

   A tool does something, and the model decides about it. A resource is only read.

   </details>

3. Add a tool for shopping to the kitchen. What has to be changed in the assistant?

   <details><summary>Answer</summary>

   Nothing. It asks for the tools when it is plugged in.

   </details>

## Sources

- The specification of the Model Context Protocol, modelcontextprotocol.io, and its library for Python.

## The same, written in another way

- [05-tool-protocol-v1](../05-tool-protocol-v1): by hand

---

Agents. [All projects](../../index.md)
