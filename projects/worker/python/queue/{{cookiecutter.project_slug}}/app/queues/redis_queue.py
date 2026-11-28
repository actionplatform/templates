"""Redis queue using the reliable pattern.

`pop` moves the message from the queue list to a per-worker processing list
(`BLMOVE`), so a crash never loses it; `ack` removes it from there and `fail`
moves it to `<queue>:failed`. `recover` returns whatever a previous run of the
same worker id left in its processing list.
"""

from typing import cast

import redis

from app.queues.base import Delivery


class RedisQueue:
    def __init__(self, client: "redis.Redis", name: str, worker_id: str):
        self._client = client
        self._name = name
        self._processing = f"{name}:processing:{worker_id}"
        self._failed = f"{name}:failed"

    @classmethod
    def from_url(cls, url: str, name: str, worker_id: str) -> "RedisQueue":
        return cls(
            redis.Redis.from_url(url, decode_responses=True), name, worker_id
        )

    def push(self, body: str) -> None:
        self._client.rpush(self._name, body)

    def pop(self, timeout: float) -> Delivery | None:
        body = cast(
            "str | None",
            self._client.blmove(
                self._name,
                self._processing,
                cast(int, timeout),
                "LEFT",
                "RIGHT",
            ),
        )

        return Delivery(body) if body is not None else None

    def ack(self, delivery: Delivery) -> None:
        self._client.lrem(self._processing, 1, delivery.body)

    def fail(self, delivery: Delivery) -> None:
        pipe = self._client.pipeline()
        pipe.lrem(self._processing, 1, delivery.body)
        pipe.rpush(self._failed, delivery.body)
        pipe.execute()

    def recover(self) -> int:
        count = 0

        while self._client.lmove(
            self._processing, self._name, "RIGHT", "LEFT"
        ):
            count += 1

        return count

    def close(self) -> None:
        self._client.close()
