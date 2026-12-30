"""An assistant with sockets: it plugs in as many servers as you like, and a real model uses their tools."""

import sys
from contextlib import AsyncExitStack
from pathlib import Path

from mcp import Client, StdioServerParameters
from model import ask

HERE = Path(__file__).parent
SERVERS = ["kitchen.py", "calendar_server.py"]
RULES = "You help a family at home. Use the tools to find out what is in the kitchen or in the calendar. Answer in one short sentence."
QUESTIONS = [
    ("How many eggs do we have?", "in_store", "7"),
    ("Do we still have milk?", "in_store", "1"),
    ("What is on at the weekend, on Saturday?", "what_is_on", "ida"),
    ("Is there anything on Monday?", "what_is_on", "swimming"),
    ("Say good morning to the children.", None, "morning"),
]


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


async def exam(home: Home) -> int:
    """Right tool, or rightly none, and the right thing in the answer?"""
    n = 0
    for q, tool, want in QUESTIONS:
        said, used = await home.answer(q)
        n += (used[0].split(":")[0] if used else None) == tool and want in said.lower()
    return n
