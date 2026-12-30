"""Tests of the plug."""

import json
import sys
from pathlib import Path

import pytest
from plug import Client, Server


def ask(s, method, number=1, **more):
    return json.loads(s.answer(json.dumps({"jsonrpc": "2.0", "id": number, "method": method, "params": more})))


@pytest.fixture
def server():
    s = Server("test")

    @s.tool
    def double(n: int) -> int:
        """Twice as much."""
        return 2 * n

    ask(s, "initialize")
    s.answer('{"jsonrpc": "2.0", "method": "notifications/initialized"}')
    return s


def test_a_card_is_read_off_the_function(server):
    card = ask(server, "tools/list")["result"]["tools"][0]
    assert card == {"name": "double", "description": "Twice as much.", "inputSchema": {"type": "object", "properties": {"n": {"type": "integer"}}, "required": ["n"]}}


@pytest.mark.parametrize("given, bad, text", [({"n": 4}, False, "8"), ({}, True, "n is missing"), ({"n": "4"}, True, "n has to be of the kind integer"), ({"n": 1, "x": 1}, True, "x is not known here")])
def test_inputs_are_checked(server, given, bad, text):
    r = ask(server, "tools/call", 9, name="double", arguments=given)
    assert r["id"] == 9 and r["result"] == {"content": [{"type": "text", "text": text}], "isError": bad}


def test_whoever_does_not_say_hello_gets_nothing():
    assert ask(Server("x"), "tools/list")["error"]["message"] == "please say hello first"


def test_nonsense_is_answered_politely(server):
    assert json.loads(server.answer("hm"))["error"]["code"] == -32700 and ask(server, "dance")["error"]["code"] == -32601
    assert ask(server, "tools/call", name="fly")["error"]["code"] == -32602 and server.answer('{"method": "notifications/x"}') is None


def test_two_real_programs():
    with Client([sys.executable, str(Path(__file__).parent / "kitchen.py")]) as c:
        assert c.call("use_up", thing="eggs", pieces=2) == (True, "4 of eggs left") and c.call("in_store", thing="eggs") == (True, "4")
        with pytest.raises(RuntimeError, match="unknown: fly"):
            c.call("fly")
    assert c.program.returncode == 0
