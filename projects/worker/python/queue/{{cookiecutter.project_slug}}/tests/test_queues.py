import fakeredis
import pytest

from app.config import Settings
from app.queues import MemoryQueue, RedisQueue, create


def take(queue):
    delivery = queue.pop(0.01)
    assert delivery is not None

    return delivery


@pytest.fixture(params=["memory", "redis"])
def queue(request):
    if request.param == "memory":
        return MemoryQueue()

    client = fakeredis.FakeRedis(decode_responses=True)

    return RedisQueue(client, "jobs", "w1")


def test_pop_returns_messages_in_order(queue):
    queue.push("a")
    queue.push("b")

    assert take(queue).body == "a"
    assert take(queue).body == "b"


def test_pop_returns_none_when_empty(queue):
    assert queue.pop(0.01) is None


def test_ack_settles_the_message(queue):
    queue.push("a")
    queue.ack(take(queue))

    assert queue.recover() == 0
    assert queue.pop(0.01) is None


def test_unsettled_message_is_recovered(queue):
    queue.push("a")
    queue.pop(0.01)

    assert queue.pop(0.01) is None
    assert queue.recover() == 1
    assert take(queue).body == "a"


def test_recover_keeps_the_original_order(queue):
    queue.push("a")
    queue.push("b")
    queue.pop(0.01)
    queue.pop(0.01)
    queue.push("c")

    assert queue.recover() == 2
    assert [take(queue).body for _ in range(3)] == ["a", "b", "c"]


def test_fail_parks_the_message(queue):
    queue.push("a")
    queue.fail(take(queue))

    assert queue.recover() == 0
    assert queue.pop(0.01) is None


def test_redis_fail_lands_in_the_failed_list():
    client = fakeredis.FakeRedis(decode_responses=True)
    queue = RedisQueue(client, "jobs", "w1")
    queue.push("a")
    queue.fail(take(queue))

    assert client.lrange("jobs:failed", 0, -1) == ["a"]
    assert client.llen("jobs:processing:w1") == 0


def test_redis_workers_keep_separate_processing_lists():
    client = fakeredis.FakeRedis(decode_responses=True)
    first = RedisQueue(client, "jobs", "w1")
    second = RedisQueue(client, "jobs", "w2")
    first.push("a")
    first.pop(0.01)

    assert second.recover() == 0
    assert first.recover() == 1


def test_create_picks_the_backend():
    assert isinstance(create(Settings(backend="memory")), MemoryQueue)
    assert isinstance(create(Settings(backend="redis")), RedisQueue)

    with pytest.raises(ValueError, match="unknown QUEUE_BACKEND"):
        create(Settings(backend="nope"))
