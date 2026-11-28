# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}A long-running consumer. It takes messages from a queue, runs the handler each one names, and keeps running until it receives `SIGTERM` or `SIGINT`; it then finishes the message in flight and exits `0`. It logs to stdout, reads its config from the environment and answers `GET /health`.

## Install

```bash
poetry install --with dev,code-quality
```

## Run

```bash
docker run -d -p 6379:6379 redis:7
poetry run python -m app
```

Push a message (JSON with the handler's name and its payload):

```bash
redis-cli RPUSH jobs '{"handler": "greet", "payload": {"name": "Ada"}}'
curl localhost:8000/health
```

| Variable | Default | Effect |
|---|---|---|
| `QUEUE_BACKEND` | `redis` | `redis` or `memory` |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection |
| `QUEUE_NAME` | `jobs` | list the worker consumes |
| `WORKER_ID` | hostname | names the worker's processing list; keep it stable across restarts |
| `POLL_TIMEOUT` | `2` | seconds a blocking pop waits; also the longest a stop signal waits when idle |
| `PORT` | `8000` | `/health` port |
| `HEALTH_FILE` | empty | when set, touched on every loop and removed on exit |
| `LOG_LEVEL` | `INFO` | logging level |

See `.env.example`.

## Handlers

Register a function by name in `app/handlers.py`:

```python
@registry.register("send-email")
def send_email(payload: dict) -> None:
    deliver(payload["to"])
```

A handler that returns acknowledges the message. One that raises, an unknown handler name or a body that is not a JSON object moves the message to `<queue>:failed` and the worker carries on.

## Reliability

With Redis the pop is `BLMOVE jobs jobs:processing:<WORKER_ID>`: a message is never only in memory. It leaves the processing list on success (`LREM`) or moves to `<queue>:failed`. On start the worker puts back whatever its own processing list still holds, so a crash or a `SIGKILL` redelivers the message (at least once; make handlers idempotent). Run several replicas with distinct `WORKER_ID`s.

## Queue backends

`app/queues/base.py` defines the `Queue` protocol: `push`, `pop`, `ack`, `fail`, `recover`, `close`. Implement it, add the backend to `create` in `app/queues/__init__.py` and select it with `QUEUE_BACKEND`. `memory` is the in-process backend the tests use.

## Health

`GET /health` answers `200 {"status": "ok"}` while the worker runs and `503` once it is stopping. The server is stdlib `http.server` on a thread. The Dockerfile's `HEALTHCHECK` calls it. With `HEALTH_FILE` set, a file-based probe can check its mtime instead.

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run --rm -e REDIS_URL=redis://host:6379/0 {{ cookiecutter.project_slug }}
```

`docker stop` sends `SIGTERM`; the worker exits within `POLL_TIMEOUT` plus the time its current handler needs, inside Docker's default 10 s grace period for short handlers.

## Test / lint

```bash
poetry run pytest
poetry run ruff check .
poetry run ruff format --check .
poetry run mypy --config-file .code_quality/mypy.ini .
```

## Layout

```
app/
├── __init__.py      __version__
├── __main__.py      logging, signals, health server, exit code
├── config.py        Settings read from the environment
├── handlers.py      registry and the example handler
├── health.py        /health server and health file
├── worker.py        the consume loop
└── queues/
    ├── base.py          Queue protocol
    ├── memory.py        in-process backend
    ├── redis_queue.py   Redis backend
    └── __init__.py      create(settings)
tests/
Dockerfile
```
