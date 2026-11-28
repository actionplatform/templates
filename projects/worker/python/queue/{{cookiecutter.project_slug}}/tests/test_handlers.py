import json
import logging

import pytest

from app.handlers import Registry, UnknownHandler, registry


def test_dispatch_calls_the_named_handler_with_the_payload():
    seen: list[dict] = []
    local = Registry()
    local.register("save")(seen.append)

    local.dispatch(json.dumps({"handler": "save", "payload": {"id": 1}}))

    assert seen == [{"id": 1}]


def test_dispatch_defaults_to_an_empty_payload():
    seen: list[dict] = []
    local = Registry()
    local.register("save")(seen.append)

    local.dispatch(json.dumps({"handler": "save"}))

    assert seen == [{}]


def test_unknown_handler_raises():
    with pytest.raises(UnknownHandler):
        Registry().dispatch(json.dumps({"handler": "missing"}))


def test_invalid_json_raises():
    with pytest.raises(ValueError):
        Registry().dispatch("not json")


def test_non_object_message_raises():
    with pytest.raises(ValueError, match="JSON object"):
        Registry().dispatch("[1]")


def test_greet_handler_logs(caplog):
    body = json.dumps({"handler": "greet", "payload": {"name": "Ada"}})

    with caplog.at_level(logging.INFO):
        registry.dispatch(body)

    assert "hello, Ada" in caplog.text
