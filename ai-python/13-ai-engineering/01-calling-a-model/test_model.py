"""Tests of the wire, with a small service of our own that needs no model."""

import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from model import Chat, Model, paid_service


@pytest.fixture
def service():
    seen, plan = [], []

    class Desk(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            seen.append((body, self.headers.get("Authorization")))
            code = plan.pop(0) if plan else 200
            self.send_response(code)
            self.end_headers()
            if code == 200:
                out = {"choices": [{"message": {"content": f" {len(body['messages'])} "}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 7, "completion_tokens": 1}}
                self.wfile.write(json.dumps(out).encode())

        def log_message(self, *_):
            pass

    s = HTTPServer(("127.0.0.1", 0), Desk)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_port}", seen, plan
    s.shutdown()
    s.server_close()


def test_the_key_travels_in_the_head_and_not_in_the_text(service):
    address, seen, _ = service
    assert Model(address, "x", "test-key", None).ask([{"role": "user", "content": "hi"}])["text"] == "1"
    assert seen[0][1] == "Bearer test-key" and "test-key" not in json.dumps(seen[0][0])


def test_a_busy_service_is_asked_again(service):
    address, seen, plan = service
    plan += [429, 503]
    assert Model(address, "x", tape=None).ask([])["read"] == 7 and len(seen) == 3


def test_our_own_mistakes_are_not_repeated(service):
    address, seen, plan = service
    plan += [401]
    with pytest.raises(RuntimeError, match="401"):
        Model(address, "x", tape=None).ask([])
    assert len(seen) == 1


def test_the_tape_saves_calls(service, tmp_path):
    address, seen, _ = service
    for _ in range(2):
        Model(address, "x", tape=tmp_path / "t.json").ask([])
    assert len(seen) == 1


def test_the_chat_sends_everything_along(service):
    c = Chat(Model(service[0], "x", tape=None), "rules")
    assert [c("a"), c("b")] == ["2", "4"]


def test_nobody_at_home():
    with pytest.raises(RuntimeError, match="nobody answers"):
        Model("http://127.0.0.1:9", "x", tape=None).ask([])


def test_the_paid_service_is_read_from_the_environment(monkeypatch):
    for k, v in (("ADDRESS", "a"), ("NAME", "b"), ("KEY", "c")):
        monkeypatch.setenv(f"MODEL_{k}", v)
    assert paid_service() == {"address": "a", "name": "b", "key": "c"}
