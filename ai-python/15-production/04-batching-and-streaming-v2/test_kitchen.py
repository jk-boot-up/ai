"""Tests of the kitchen."""

import asyncio

import pytest
from kitchen import ANSWERS, Full, Kitchen, evening, learn


@pytest.fixture(scope="module")
def cook():
    return learn()


def test_the_cook_knows_the_recipes(cook):
    _, g = asyncio.run(evening(cook, 1, [(0, d) for d in ANSWERS]))
    assert [x.text for x in g] == list(ANSWERS.values())


def test_together_is_the_same_as_alone_but_quicker(cook):
    orders = [(i, d) for i, d in enumerate([*ANSWERS, *ANSWERS])]
    (a, x), (b, y) = asyncio.run(evening(cook, 1, orders)), asyncio.run(evening(cook, 6, orders))
    assert [g.text for g in x] == [g.text for g in y] and b.steps < a.steps / 3


def test_letters_arrive_one_by_one_and_leaving_frees_the_seat(cook):
    async def visit():
        k = Kitchen(cook, seats=1)
        work, seen = asyncio.create_task(k.run()), ""
        stream = k.answer("cake")
        async for c in stream:
            seen += c
            if len(seen) == 5:
                break
        await stream.aclose()
        tea = "".join([c async for c in k.answer("tea")])
        work.cancel()
        return seen, tea, k.steps
    seen, tea, steps = asyncio.run(visit())
    assert seen == ANSWERS["cake"][:5] and tea == ANSWERS["tea"] and steps < len(ANSWERS["cake"])


def test_a_full_room_says_so(cook):
    k = Kitchen(cook, room=2)
    k.order("tea"), k.order("tea")
    with pytest.raises(Full):
        k.order("tea")
