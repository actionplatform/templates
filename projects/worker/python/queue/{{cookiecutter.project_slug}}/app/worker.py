"""The consume loop: one message at a time, finishing the in-flight one on stop."""

import logging
import threading
from collections.abc import Callable

from app.handlers import Registry
from app.queues import Delivery, Queue

logger = logging.getLogger(__name__)

BACKOFF = 1.0


class Worker:
    def __init__(
        self,
        queue: Queue,
        registry: Registry,
        poll_timeout: float = 2.0,
        on_tick: Callable[[], None] | None = None,
    ) -> None:
        self._queue = queue
        self._registry = registry
        self._poll_timeout = poll_timeout
        self._on_tick = on_tick
        self._stop = threading.Event()
        self.processed = 0

    @property
    def running(self) -> bool:
        return not self._stop.is_set()

    def stop(self) -> None:
        self._stop.set()

    def run(self) -> None:
        recovered = self._queue.recover()

        if recovered:
            logger.info("requeued %d unfinished message(s)", recovered)

        while self.running:
            if self._on_tick:
                self._on_tick()

            try:
                delivery = self._queue.pop(self._poll_timeout)
            except Exception:
                logger.exception("queue unavailable, retrying")
                self._stop.wait(BACKOFF)

                continue

            if delivery is None:
                continue

            self._handle(delivery)

        logger.info("worker stopped after %d message(s)", self.processed)

    def _handle(self, delivery: Delivery) -> None:
        try:
            self._registry.dispatch(delivery.body)
        except Exception as error:
            logger.error("message failed: %s", error)
            self._queue.fail(delivery)
        else:
            self._queue.ack(delivery)
            self.processed += 1
