"""Tests of the assistant with sockets. They start the servers, and use the recorded answers."""

import asyncio

from home import SERVERS, Home, exam


async def everything() -> dict:
    async with Home() as h:
        out = {"alone": await exam(h), "names": [await h.plug_in(s) for s in SERVERS]}
        out |= {"tools": sorted(h.tools), "eggs": await h.use("in_store", {"thing": "eggs"}), "butter": await h.use("in_store", {"thing": "butter"}), "nothing": await h.use("in_store", {})}
        return out | {"dance": await h.use("dance", {}), "saturday": await h.use("what_is_on", {"day": "Saturday"}), "all": await exam(h)}


R = asyncio.run(everything())


def test_both_servers_are_plugged_in():
    assert R["names"] == ["kitchen", "calendar"] and R["tools"] == ["in_store", "what_is_on"]


def test_each_call_reaches_its_server():
    assert R["eggs"] == "7 eggs" and "Ida" in R["saturday"]


def test_mistakes_are_explained():
    assert "only eggs, milk, flour" in R["butter"] and R["nothing"] and "no tool" in R["dance"]


def test_plugs_help():
    assert R["all"] >= 4 > R["alone"]
