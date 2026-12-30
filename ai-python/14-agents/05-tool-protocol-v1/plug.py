"""Tools that any assistant can plug in: the server and the client of a small protocol, with nothing but text lines between them.

The messages follow the Model Context Protocol: one JSON object in each line, with a question, a number, and an answer with the same number.
"""

import json
import subprocess
import sys
from collections.abc import Callable

RELEASE = "2025-06-18"
KINDS = {str: "string", int: "integer", float: "number", bool: "boolean"}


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
