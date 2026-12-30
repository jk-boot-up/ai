"""Follows an assistant at home that gets one plug after the other."""

import asyncio

from home import QUESTIONS, SERVERS, Home, exam


async def show(home: Home, question: str) -> None:
    said, used = await home.answer(question)
    print(f"  {question}")
    for u in used:
        print(f"    {u}")
    print(f"    {said}")


async def story() -> None:
    async with Home() as home:
        print("Without a plug")
        await show(home, QUESTIONS[0][0])
        print(f"  right: {await exam(home)} of {len(QUESTIONS)}")

        name = await home.plug_in(SERVERS[0])
        print("\nPlug in the kitchen")
        print(f"  {name} says hello, and brings: {', '.join(home.tools)}")
        await show(home, QUESTIONS[0][0])
        print(f"  right: {await exam(home)} of {len(QUESTIONS)}")

        name = await home.plug_in(SERVERS[1])
        print("\nAnd the calendar as well")
        print(f"  {name} says hello, and now there are: {', '.join(home.tools)}")
        await show(home, QUESTIONS[2][0])
        await show(home, QUESTIONS[4][0])
        print(f"  right: {await exam(home)} of {len(QUESTIONS)}")

        print("\nMore than tools")
        for r in (await home.clients[0].list_resources()).resources:
            text = (await home.clients[0].read_resource(r.uri)).contents[0].text
            print(f"  {r.uri}: {text}")

        print("\nSomething goes wrong")
        print(f"  butter: {await home.use('in_store', {'thing': 'butter'})}")
        print(f"  no thing at all: {'refused' if 'missing' in (await home.use('in_store', {})).lower() else 'accepted'}")
        print(f"  dance: {await home.use('dance', {})}")


def main() -> None:
    asyncio.run(story())


if __name__ == "__main__":
    main()
