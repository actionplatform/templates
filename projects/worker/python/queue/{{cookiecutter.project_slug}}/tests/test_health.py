import urllib.error
import urllib.request

import pytest

from app import health
from app.handlers import Registry
from app.queues import MemoryQueue
from app.worker import Worker


@pytest.fixture
def worker():
    return Worker(MemoryQueue(), Registry(), 0.01)


@pytest.fixture
def server(worker):
    server = health.serve(worker, 0)

    yield server

    server.shutdown()
    server.server_close()


def get(server, path: str = "/health") -> tuple[int, str]:
    url = f"http://127.0.0.1:{server.server_port}{path}"

    try:
        with urllib.request.urlopen(url) as response:
            return response.status, response.read().decode()
    except urllib.error.HTTPError as error:
        return error.code, error.read().decode()


def test_health_is_ok_while_running(server):
    assert get(server) == (200, '{"status": "ok"}')


def test_health_fails_once_stopping(server, worker):
    worker.stop()

    assert get(server) == (503, '{"status": "stopping"}')


def test_other_paths_are_not_found(server):
    assert get(server, "/nope")[0] == 404


def test_health_file_is_touched_and_removed(tmp_path):
    path = tmp_path / "alive"

    health.touch("")
    health.touch(str(path))

    assert path.exists()

    health.remove(str(path))
    health.remove(str(path))
    health.remove("")

    assert not path.exists()
