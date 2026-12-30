"""A server of its own: a kitchen that offers two tools. It is started by the assistant, and could be written in any language."""

from plug import Server

server = Server("kitchen")
STORE = {"eggs": 6, "milk": 1, "flour": 2}


@server.tool
def in_store(thing: str) -> int:
    """How many of a thing are there in the kitchen?"""
    if thing not in STORE:
        raise ValueError(f"there is no shelf for {thing}, only for {', '.join(STORE)}")
    return STORE[thing]


@server.tool
def use_up(thing: str, pieces: int) -> str:
    """Takes some pieces off the shelf."""
    if not 0 < pieces <= STORE.get(thing, 0):
        raise ValueError(f"there are only {STORE.get(thing, 0)} of {thing}")
    STORE[thing] -= pieces
    return f"{STORE[thing]} of {thing} left"


if __name__ == "__main__":
    server.run()
