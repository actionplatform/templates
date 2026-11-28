"""Handlers by name. A message is JSON: {"handler": "<name>", "payload": {...}}."""

import json
import logging
from collections.abc import Callable
from typing import Any

logger = logging.getLogger(__name__)

Handler = Callable[[dict[str, Any]], None]


class UnknownHandler(Exception):
    pass


class Registry:
    def __init__(self) -> None:
        self._handlers: dict[str, Handler] = {}

    def register(self, name: str) -> Callable[[Handler], Handler]:
        def decorator(func: Handler) -> Handler:
            self._handlers[name] = func

            return func

        return decorator

    def dispatch(self, body: str) -> None:
        message = json.loads(body)

        if not isinstance(message, dict):
            raise ValueError("message must be a JSON object")

        name = message.get("handler")
        handler = self._handlers.get(name) if isinstance(name, str) else None

        if handler is None:
            raise UnknownHandler(f"no handler registered for {name!r}")

        handler(message.get("payload") or {})


registry = Registry()


@registry.register("greet")
def greet(payload: dict[str, Any]) -> None:
    logger.info("hello, %s", payload.get("name", "world"))
