from app.config import Settings


def test_defaults():
    settings = Settings.from_env({})

    assert settings.backend == "redis"
    assert settings.redis_url == "redis://localhost:6379/0"
    assert settings.queue == "jobs"
    assert settings.poll_timeout == 2.0
    assert settings.port == 8000
    assert settings.health_file == ""
    assert settings.log_level == "INFO"
    assert settings.worker_id


def test_reads_the_variables():
    settings = Settings.from_env(
        {
            "QUEUE_BACKEND": "Memory",
            "REDIS_URL": "redis://redis:6379/1",
            "QUEUE_NAME": "emails",
            "WORKER_ID": "w9",
            "POLL_TIMEOUT": "0.5",
            "PORT": "9000",
            "HEALTH_FILE": "/tmp/alive",
            "LOG_LEVEL": "debug",
        }
    )

    assert settings == Settings(
        backend="memory",
        redis_url="redis://redis:6379/1",
        queue="emails",
        worker_id="w9",
        poll_timeout=0.5,
        port=9000,
        health_file="/tmp/alive",
        log_level="DEBUG",
    )
