"""Queue backends. Add one by implementing `Queue` and registering it here."""

from app.config import Settings
from app.queues.base import Delivery, Queue
from app.queues.memory import MemoryQueue
from app.queues.redis_queue import RedisQueue

__all__ = ["Delivery", "MemoryQueue", "Queue", "RedisQueue", "create"]


def create(settings: Settings) -> Queue:
    if settings.backend == "redis":
        return RedisQueue.from_url(
            settings.redis_url, settings.queue, settings.worker_id
        )

    if settings.backend == "memory":
        return MemoryQueue()

    raise ValueError(f"unknown QUEUE_BACKEND: {settings.backend}")
