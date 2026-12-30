"""Follows an assistant that plugs in a kitchen it has never seen before."""

import sys
from pathlib import Path

from plug import Client

KITCHEN = [sys.executable, str(Path(__file__).parent / "kitchen.py")]


def main() -> None:
    with Client(KITCHEN) as c:
        print("Say hello")
        print(f"  the other side introduces itself: {c.server}")
        print("  they are two separate programs, with a pipe between them")

        cards = c.tools()
        print("\nWhat can you do")
        for t in cards:
            wants = ", ".join(f"{k}: {v['type']}" for k, v in t["inputSchema"]["properties"].items())
            print(f"  {t['name']} ({wants}): {t['description']}")

        ok, text = c.call("in_store", thing="eggs")
        print("\nUse a tool")
        print(f"  asked:    {c.log[-2]}")
        print(f"  answered: {c.log[-1]}")
        print(f"  so there are {text} eggs")

        print("\nSomething goes wrong")
        for name, given in (("in_store", {"thing": "butter"}), ("use_up", {"thing": "eggs", "pieces": "two"}), ("use_up", {"thing": "eggs", "pieces": 2})):
            ok, text = c.call(name, **given)
            print(f"  {name} {given}: {'done' if ok else 'not done'}, {text}")

        print("\nCount the plugs")
        for a, t in ((3, 4), (10, 50)):
            print(f"  {a} assistants and {t} tools: {a * t} special cables, or {a + t} plugs")


if __name__ == "__main__":
    main()
