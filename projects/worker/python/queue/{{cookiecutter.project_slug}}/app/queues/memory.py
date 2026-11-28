"""In-process queue for tests and local runs."""

import threading
from collections import deque

from app.queues.base import Delivery


class MemoryQueue:
    def __init__(self) -> None:
        self._ready: deque[str] = deque()
        self._reserved: list[str] = []
        self.failed: list[str] = []
        self._cond = threading.Condition()

    def push(self, body: str) -> None:
        with self._cond:
            self._ready.append(body)
            self._cond.notify()

    def pop(self, timeout: float) -> Delivery | None:
        with self._cond:
            if not self._ready:
                self._cond.wait(timeout)

            if not self._ready:
                return None

            body = self._ready.popleft()
            self._reserved.append(body)

            return Delivery(body)

    def ack(self, delivery: Delivery) -> None:
        with self._cond:
            self._reserved.remove(delivery.body)

    def fail(self, delivery: Delivery) -> None:
        with self._cond:
            self._reserved.remove(delivery.body)
            self.failed.append(delivery.body)

    def recover(self) -> int:
        with self._cond:
            count = len(self._reserved)
            self._ready.extendleft(reversed(self._reserved))
            self._reserved.clear()

            return count

    def close(self) -> None:
        return None

    def __len__(self) -> int:
        with self._cond:
            return len(self._ready)
