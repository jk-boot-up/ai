"""A second server, by other people: a family calendar. It knows nothing about the kitchen."""

from mcp.server import MCPServer

server = MCPServer("calendar", log_level="ERROR")
DATES = {"monday": "swimming", "saturday": "birthday of Ida, eight guests"}


@server.tool()
def what_is_on(day: str) -> str:
    """What does the family have on a day of the week? The day is one word, such as Monday."""
    return DATES.get(day.lower(), "nothing")


if __name__ == "__main__":
    server.run()
