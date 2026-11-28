"""`python -m app`: runs the worker until SIGTERM or SIGINT, then exits 0."""

import logging
import signal
import sys

from app import health, queues
from app.config import Settings
from app.handlers import registry
from app.worker import Worker

logger = logging.getLogger("app")


def main() -> int:
    settings = Settings.from_env()
    logging.basicConfig(
        stream=sys.stdout,
        level=getattr(logging, settings.log_level, logging.INFO),
        format="%(asctime)s %(levelname)s %(message)s",
    )
    queue = queues.create(settings)
    worker = Worker(
        queue,
        registry,
        settings.poll_timeout,
        on_tick=lambda: health.touch(settings.health_file),
    )

    def shutdown(signum: int, _frame: object) -> None:
        logger.info(
            "received %s, finishing the current message",
            signal.Signals(signum).name,
        )
        worker.stop()

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)
    server = health.serve(worker, settings.port)
    logger.info(
        "consuming %s from %s, health on :%d",
        settings.queue,
        settings.backend,
        server.server_port,
    )

    try:
        worker.run()
    finally:
        server.shutdown()
        server.server_close()
        health.remove(settings.health_file)
        queue.close()

    return 0


if __name__ == "__main__":
    sys.exit(main())
