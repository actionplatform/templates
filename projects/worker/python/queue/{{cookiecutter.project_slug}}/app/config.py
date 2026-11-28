"""Settings read from the environment."""

import os
import socket
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    backend: str = "redis"
    redis_url: str = "redis://localhost:6379/0"
    queue: str = "jobs"
    worker_id: str = ""
    poll_timeout: float = 2.0
    port: int = 8000
    health_file: str = ""
    log_level: str = "INFO"

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None) -> "Settings":
        env = dict(os.environ) if env is None else env
        defaults = cls()

        return cls(
            backend=env.get("QUEUE_BACKEND", defaults.backend).lower(),
            redis_url=env.get("REDIS_URL", defaults.redis_url),
            queue=env.get("QUEUE_NAME", defaults.queue),
            worker_id=env.get("WORKER_ID") or socket.gethostname(),
            poll_timeout=float(env.get("POLL_TIMEOUT", defaults.poll_timeout)),
            port=int(env.get("PORT", defaults.port)),
            health_file=env.get("HEALTH_FILE", defaults.health_file),
            log_level=env.get("LOG_LEVEL", defaults.log_level).upper(),
        )
