# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}## Run

```bash
mix deps.get
mix phx.server        # http://localhost:8000/health
```

In production `PORT` overrides the listen port (default `8000`) and `SECRET_KEY_BASE` is required (`mix phx.gen.secret`).

## Endpoints

| Method | Path | Answer |
|---|---|---|
| GET | `/health` | `{"status": "ok", "version": "..."}` |
| GET | `/api/v1/items` | every item |
| POST | `/api/v1/items` | `201` with the item; `422` for an empty or longer-than-40 name |
| GET | `/api/v1/items/{id}` | the item or `404` |

## Test / lint

```bash
mix test
mix format --check-formatted
mix credo --strict
```

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run --rm -p 8000:8000 -e SECRET_KEY_BASE="$(openssl rand -base64 48)" {{ cookiecutter.project_slug }}
```

The image builds a `mix release` and runs it on a slim Debian as a non-root user.

## Layout

```
mix.exs, mix.lock         dependencies and release
config/                   config; runtime.exs reads the environment
lib/{{ cookiecutter.package_name }}/        application and the items context
lib/{{ cookiecutter.package_name }}_web/    endpoint, router, controllers
test/                     ExUnit tests
```

There is no database: add `ecto_sql` and a repo when one is needed.
