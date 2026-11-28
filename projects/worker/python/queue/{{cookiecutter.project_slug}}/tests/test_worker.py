import json
import threading

from app.handlers import Registry
from app.queues import MemoryQueue
from app.worker import Worker


def message(handler: str, **payload) -> str:
    return json.dumps({"handler": handler, "payload": payload})


def run_until(worker: Worker, done: threading.Event) -> None:
    thread = threading.Thread(target=worker.run)
    thread.start()
    assert done.wait(2)
    worker.stop()
    thread.join(2)
    assert not thread.is_alive()


def test_consumes_and_acks_messages():
    queue = MemoryQueue()
    registry = Registry()
    done = threading.Event()
    seen = []

    @registry.register("save")
    def save(payload):
        seen.append(payload["n"])

        if len(seen) == 2:
            done.set()

    queue.push(message("save", n=1))
    queue.push(message("save", n=2))
    worker = Worker(queue, registry, poll_timeout=0.01)
    run_until(worker, done)

    assert seen == [1, 2]
    assert queue.recover() == 0
    assert worker.processed == 2


def test_failing_messages_are_parked_and_the_loop_continues():
    queue = MemoryQueue()
    registry = Registry()
    done = threading.Event()

    @registry.register("boom")
    def boom(_payload):
        raise RuntimeError("bad")

    registry.register("ok")(lambda _payload: done.set())
    queue.push(message("boom"))
    queue.push("not json")
    queue.push(message("missing"))
    queue.push(message("ok"))
    worker = Worker(queue, registry, poll_timeout=0.01)
    run_until(worker, done)

    assert len(queue.failed) == 3
    assert worker.processed == 1


def test_stop_finishes_the_in_flight_message():
    queue = MemoryQueue()
    registry = Registry()
    started = threading.Event()
    release = threading.Event()
    finished = []

    @registry.register("slow")
    def slow(_payload):
        started.set()
        release.wait(2)
        finished.append(True)

    queue.push(message("slow"))
    queue.push(message("slow"))
    worker = Worker(queue, registry, poll_timeout=0.01)
    thread = threading.Thread(target=worker.run)
    thread.start()
    assert started.wait(2)
    worker.stop()
    release.set()
    thread.join(2)

    assert not thread.is_alive()
    assert finished == [True]
    assert worker.processed == 1
    assert len(queue) == 1
    assert queue.recover() == 0


def test_run_recovers_unsettled_messages_first():
    queue = MemoryQueue()
    registry = Registry()
    done = threading.Event()
    registry.register("ok")(lambda _payload: done.set())
    queue.push(message("ok"))
    queue.pop(0.01)
    worker = Worker(queue, registry, poll_timeout=0.01)
    run_until(worker, done)

    assert worker.processed == 1


def test_queue_errors_do_not_stop_the_worker(monkeypatch):
    monkeypatch.setattr("app.worker.BACKOFF", 0.01)
    queue = MemoryQueue()
    registry = Registry()
    done = threading.Event()
    registry.register("ok")(lambda _payload: done.set())
    real_pop = queue.pop
    calls = []

    def flaky(timeout):
        calls.append(1)

        if len(calls) == 1:
            raise ConnectionError("down")

        return real_pop(timeout)

    monkeypatch.setattr(queue, "pop", flaky)
    queue.push(message("ok"))
    worker = Worker(queue, registry, poll_timeout=0.01)
    run_until(worker, done)

    assert len(calls) >= 2
    assert worker.processed == 1


def test_on_tick_runs_every_iteration():
    ticks = []
    done = threading.Event()

    def tick():
        ticks.append(1)

        if len(ticks) >= 3:
            done.set()

    worker = Worker(MemoryQueue(), Registry(), 0.01, on_tick=tick)
    run_until(worker, done)

    assert len(ticks) >= 3
