"""The kitchen again, this time with the official library. It is a program of its own."""

from mcp.server import MCPServer

server = MCPServer("kitchen", log_level="ERROR")
STORE = {"eggs": 7, "milk": 1, "flour": 2}


@server.tool()
def in_store(thing: str) -> str:
    """How many of a food are there in the kitchen? The food is one word in the plural, such as apples."""
    return f"{STORE[thing]} {thing}" if thing in STORE else f"no {thing}, there are only {', '.join(STORE)}"


@server.resource("kitchen://rules")
def rules() -> str:
    """What everybody has to know who uses this kitchen."""
    return "Please buy new eggs when there are fewer than four."


if __name__ == "__main__":
    server.run()
