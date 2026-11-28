import os
import signal
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))

        return int(sock.getsockname()[1])


def start(port: int, **extra: str) -> subprocess.Popen[str]:
    return subprocess.Popen(
        [sys.executable, "-m", "app"],
        cwd=ROOT,
        env={
            **os.environ,
            "QUEUE_BACKEND": "memory",
            "POLL_TIMEOUT": "0.1",
            "PORT": str(port),
            **extra,
        },
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )


def wait_healthy(process: subprocess.Popen[str], port: int) -> None:
    deadline = time.monotonic() + 10
    url = f"http://127.0.0.1:{port}/health"

    while time.monotonic() < deadline:
        assert process.poll() is None

        try:
            with urllib.request.urlopen(url, timeout=1) as response:
                if response.status == 200:
                    return
        except OSError:
            time.sleep(0.1)

    raise AssertionError("worker never became healthy")


def test_sigterm_exits_zero(tmp_path):
    port = free_port()
    alive = tmp_path / "alive"
    process = start(port, HEALTH_FILE=str(alive))

    try:
        wait_healthy(process, port)
        assert alive.exists()
        process.send_signal(signal.SIGTERM)
        output, _ = process.communicate(timeout=10)
    finally:
        process.kill()

    assert process.returncode == 0
    assert "received SIGTERM" in output
    assert "worker stopped" in output
    assert not alive.exists()


def test_sigint_exits_zero():
    port = free_port()
    process = start(port)

    try:
        wait_healthy(process, port)
        process.send_signal(signal.SIGINT)
        process.communicate(timeout=10)
    finally:
        process.kill()

    assert process.returncode == 0


def test_unknown_backend_exits_nonzero():
    process = start(free_port(), QUEUE_BACKEND="nope")
    output, _ = process.communicate(timeout=10)

    assert process.returncode != 0
    assert "unknown QUEUE_BACKEND" in output
