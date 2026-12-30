# Tool Protocol

**In the past, every telephone had its own charger. Then came one plug for all of them. For tools that assistants use, there is such a plug, too.**

![the number links question and answer](docs/images/use-a-tool.svg)

An assistant is only really useful when it has tools: a calendar, a search, a kitchen list. But if every assistant needs its own cable to every tool, nobody can keep up with the work.

Here, you build both sides of a common plug yourself, a server that offers tools and a client that uses them, with nothing but lines of text in between. It follows the Model Context Protocol. No model is needed for it.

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
| **MCP** | Model Context Protocol: a common language between assistants and tools |
| **server** | the side that offers tools |
| **client** | the side that uses them |
| **JSON-RPC** | questions and answers as lines of text, each pair with the same number |
| **schema** | says what a tool needs, and of which kind |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to find a tool among n | O(1) | O(1) | O(1) |
| Time to list them | O(n) | O(n) | O(n) |
| Cables for a assistants and t tools | O(a + t), with the plug | the same | O(a · t), without it |

This is a small part of the protocol: saying hello, listing tools, and using them. The real one can also offer documents and finished prompts.

## The code

From [plug.py](plug.py):

```python
class Server:
    """Offers tools. It knows nothing about who is asking, and nothing about models."""

    def __init__(self, name: str) -> None:
        self.name, self.tools, self.ready = name, {}, False

    def tool(self, f: Callable) -> Callable:
        """Turns a function into a tool. Its name, its description and its inputs are read off the function itself."""
        inputs = {k: {"type": KINDS[v]} for k, v in f.__annotations__.items() if k != "return"}
        wants = {"type": "object", "properties": inputs, "required": list(inputs)}
        self.tools[f.__name__] = (f, {"name": f.__name__, "description": f.__doc__, "inputSchema": wants})
        return f

    def call(self, name: str, given: dict) -> dict:
        """Checks what was given, and only then runs the tool. If that goes wrong, the assistant gets the reason, so that it can try again."""
        f, card = self.tools[name]
        try:
            wanted = card["inputSchema"]["properties"]
            for k in wanted.keys() | given.keys():
                if k not in given:
                    raise ValueError(f"{k} is missing")
                if k not in wanted:
                    raise ValueError(f"{k} is not known here")
                if KINDS.get(type(given[k])) != wanted[k]["type"]:
                    raise ValueError(f"{k} has to be of the kind {wanted[k]['type']}")
            return {"content": [{"type": "text", "text": str(f(**given))}], "isError": False}
        except Exception as e:
            return {"content": [{"type": "text", "text": str(e)}], "isError": True}

    def answer(self, line: str) -> str | None:
        """One line in, one line out. A message without a number is only a notice, and gets no answer."""
        try:
            m = json.loads(line)
        except json.JSONDecodeError:
            return json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "this is not JSON"}})
        if "id" not in m:
            self.ready = self.ready or m.get("method") == "notifications/initialized"
            return None
        what, more = m.get("method"), m.get("params", {})
        if what == "initialize":
            out = {"result": {"protocolVersion": RELEASE, "capabilities": {"tools": {}}, "serverInfo": {"name": self.name, "version": "1"}}}
        elif what == "tools/list" and self.ready:
            out = {"result": {"tools": [card for _, card in self.tools.values()]}}
        elif what == "tools/call" and self.ready and more.get("name") in self.tools:
            out = {"result": self.call(more["name"], more.get("arguments", {}))}
        elif not self.ready:
            out = {"error": {"code": -32600, "message": "please say hello first"}}
        else:
            out = {"error": {"code": -32601 if what != "tools/call" else -32602, "message": f"unknown: {more.get('name', what)}"}}
        return json.dumps({"jsonrpc": "2.0", "id": m["id"], **out})

    def run(self) -> None:
        """Listens until nobody says anything any more."""
        for line in sys.stdin:
            if (out := self.answer(line)) is not None:
                print(out, flush=True)
```

```python
def tool(self, f: Callable) -> Callable:
    """Turns a function into a tool. Its name, its description and its inputs are read off the function itself."""
    inputs = {k: {"type": KINDS[v]} for k, v in f.__annotations__.items() if k != "return"}
    wants = {"type": "object", "properties": inputs, "required": list(inputs)}
    self.tools[f.__name__] = (f, {"name": f.__name__, "description": f.__doc__, "inputSchema": wants})
    return f
```

```python
def call(self, name: str, given: dict) -> dict:
    """Checks what was given, and only then runs the tool. If that goes wrong, the assistant gets the reason, so that it can try again."""
    f, card = self.tools[name]
    try:
        wanted = card["inputSchema"]["properties"]
        for k in wanted.keys() | given.keys():
            if k not in given:
                raise ValueError(f"{k} is missing")
            if k not in wanted:
                raise ValueError(f"{k} is not known here")
            if KINDS.get(type(given[k])) != wanted[k]["type"]:
                raise ValueError(f"{k} has to be of the kind {wanted[k]['type']}")
        return {"content": [{"type": "text", "text": str(f(**given))}], "isError": False}
    except Exception as e:
        return {"content": [{"type": "text", "text": str(e)}], "isError": True}
```

```python
def answer(self, line: str) -> str | None:
    """One line in, one line out. A message without a number is only a notice, and gets no answer."""
    try:
        m = json.loads(line)
    except json.JSONDecodeError:
        return json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "this is not JSON"}})
    if "id" not in m:
        self.ready = self.ready or m.get("method") == "notifications/initialized"
        return None
    what, more = m.get("method"), m.get("params", {})
    if what == "initialize":
        out = {"result": {"protocolVersion": RELEASE, "capabilities": {"tools": {}}, "serverInfo": {"name": self.name, "version": "1"}}}
    elif what == "tools/list" and self.ready:
        out = {"result": {"tools": [card for _, card in self.tools.values()]}}
    elif what == "tools/call" and self.ready and more.get("name") in self.tools:
        out = {"result": self.call(more["name"], more.get("arguments", {}))}
    elif not self.ready:
        out = {"error": {"code": -32600, "message": "please say hello first"}}
    else:
        out = {"error": {"code": -32601 if what != "tools/call" else -32602, "message": f"unknown: {more.get('name', what)}"}}
    return json.dumps({"jsonrpc": "2.0", "id": m["id"], **out})
```

```python
class Client:
    """Starts a server as a separate program, and talks to it through a pipe."""

    def __init__(self, command: list[str]) -> None:
        self.program = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        self.number, self.log = 0, []
        self.server = self.ask("initialize", protocolVersion=RELEASE, capabilities={}, clientInfo={"name": "home", "version": "1"})["serverInfo"]["name"]
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def send(self, message: dict) -> None:
        self.log.append(json.dumps(message))
        self.program.stdin.write(self.log[-1] + "\n")
        self.program.stdin.flush()

    def ask(self, method: str, **more) -> dict:
        self.number += 1
        self.send({"jsonrpc": "2.0", "id": self.number, "method": method, "params": more})
        self.log.append(self.program.stdout.readline().strip())
        reply = json.loads(self.log[-1])
        if reply.get("id") != self.number:
            raise RuntimeError("this answer belongs to a different question")
        if "error" in reply:
            raise RuntimeError(reply["error"]["message"])
        return reply["result"]

    def tools(self) -> list[dict]:
        return self.ask("tools/list")["tools"]

    def call(self, name: str, **given) -> tuple[bool, str]:
        r = self.ask("tools/call", name=name, arguments=given)
        return not r["isError"], r["content"][0]["text"]

    def close(self) -> None:
        self.program.stdin.close()
        self.program.wait(5)
        self.program.stdout.close()

    def __enter__(self) -> Client:
        return self

    def __exit__(self, *_) -> None:
        self.close()
```

```python
def ask(self, method: str, **more) -> dict:
    self.number += 1
    self.send({"jsonrpc": "2.0", "id": self.number, "method": method, "params": more})
    self.log.append(self.program.stdout.readline().strip())
    reply = json.loads(self.log[-1])
    if reply.get("id") != self.number:
        raise RuntimeError("this answer belongs to a different question")
    if "error" in reply:
        raise RuntimeError(reply["error"]["message"])
    return reply["result"]
```

```python
def tools(self) -> list[dict]:
    return self.ask("tools/list")["tools"]
```

```python
def call(self, name: str, given: dict) -> dict:
    """Checks what was given, and only then runs the tool. If that goes wrong, the assistant gets the reason, so that it can try again."""
    f, card = self.tools[name]
    try:
        wanted = card["inputSchema"]["properties"]
        for k in wanted.keys() | given.keys():
            if k not in given:
                raise ValueError(f"{k} is missing")
            if k not in wanted:
                raise ValueError(f"{k} is not known here")
            if KINDS.get(type(given[k])) != wanted[k]["type"]:
                raise ValueError(f"{k} has to be of the kind {wanted[k]['type']}")
        return {"content": [{"type": "text", "text": str(f(**given))}], "isError": False}
    except Exception as e:
        return {"content": [{"type": "text", "text": str(e)}], "isError": True}
```

From [kitchen.py](kitchen.py):

```python
@server.tool
def in_store(thing: str) -> int:
    """How many of a thing are there in the kitchen?"""
    if thing not in STORE:
        raise ValueError(f"there is no shelf for {thing}, only for {', '.join(STORE)}")
    return STORE[thing]
```

```python
@server.tool
def use_up(thing: str, pieces: int) -> str:
    """Takes some pieces off the shelf."""
    if not 0 < pieces <= STORE.get(thing, 0):
        raise ValueError(f"there are only {STORE.get(thing, 0)} of {thing}")
    STORE[thing] -= pieces
    return f"{STORE[thing]} of {thing} left"
```

| File | What is in it |
| --- | --- |
| [kitchen.py](kitchen.py) | A server of its own: a kitchen that offers two tools. It is started by the assistant, and could be written in any language. |
| [plug.py](plug.py) | Tools that any assistant can plug in: the server and the client of a small protocol, with nothing but text lines between them. |
| [demo.py](demo.py) | Follows an assistant that plugs in a kitchen it has never seen before. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_plug.py](test_plug.py) | Tests of the plug. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Printing something else on the same line | The server talks through its output. A stray print there destroys the conversation. |
| A poor description | The model chooses a tool only by its name and description. Write them as if for a new colleague. |
| Plugging in servers from strangers without looking | A server is a program on your computer, and may do whatever you may do |

## When to use it, and when not

- **Yes:** If several assistants are to use the same tools, or if tools come from somebody else
- **No:** If one program uses only its own two functions: then call them directly

## Try it yourself

1. 5 assistants are to use 20 tools. How many cables are there with and without the plug?

   <details><summary>Answer</summary>

   25 with it, and 100 without it.

   </details>

2. Why does each question have a number?

   <details><summary>Answer</summary>

   So that it is clear which answer belongs to it.

   </details>

3. What happens if a tool fails?

   <details><summary>Answer</summary>

   The assistant gets the reason as an answer, and can try something else.

   </details>

## Sources

- Model Context Protocol, specification at modelcontextprotocol.io; JSON-RPC Working Group, *JSON-RPC Specification*, 2010.

## The same, written in another way

- 05-tool-protocol-v2: with the usual library, not written yet

---

Agents. [All projects](../../index.md)
