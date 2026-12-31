import io
import json

import pytest

from fieldmap import web


def test_fetch_json_reads_the_response_as_the_named_client(monkeypatch):
    seen = {}

    def fake_urlopen(request, timeout):
        seen["agent"] = request.get_header("User-agent")
        return io.BytesIO(json.dumps({"results": []}).encode())

    monkeypatch.setattr(web.urllib.request, "urlopen", fake_urlopen)
    assert web.fetch_json("https://x.org") == {"results": []}
    assert seen["agent"] == web.USER_AGENT


def answers(*replies):
    """An urlopen that gives each reply in turn: an HTTP code or a body."""
    queue = list(replies)

    def fake_urlopen(request, timeout):
        reply = queue.pop(0)
        if isinstance(reply, int):
            raise web.urllib.error.HTTPError(
                request.full_url, reply, "refused", {}, None
            )
        return io.BytesIO(json.dumps(reply).encode())

    return fake_urlopen


def test_fetch_json_tries_a_server_error_again_after_a_doubling_wait(
    monkeypatch,
):
    waits = []
    monkeypatch.setattr(
        web.urllib.request, "urlopen", answers(504, 502, {"results": [1]})
    )
    assert web.fetch_json("https://x.org", waits.append) == {"results": [1]}
    assert waits == [5, 10]


def test_fetch_json_raises_a_server_error_that_outlasts_every_wait(
    monkeypatch,
):
    waits = []
    monkeypatch.setattr(
        web.urllib.request, "urlopen", answers(504, 504, 504, 503)
    )
    with pytest.raises(web.urllib.error.HTTPError) as error:
        web.fetch_json("https://x.org", waits.append)
    assert error.value.code == 503
    assert waits == [5, 10, 20]


def test_fetch_json_raises_a_refusal_without_waiting(monkeypatch):
    waits = []
    monkeypatch.setattr(web.urllib.request, "urlopen", answers(429))
    with pytest.raises(web.urllib.error.HTTPError) as error:
        web.fetch_json("https://x.org", waits.append)
    assert error.value.code == 429
    assert waits == []
