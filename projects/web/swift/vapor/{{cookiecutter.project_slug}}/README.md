# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}## Run

```bash
swift run App        # http://localhost:8000/health
```

`PORT` overrides the listen port (default `8000`): the platform sets it when it runs the app.

## Endpoints

| Method | Path | Answer |
|---|---|---|
| GET | `/health` | `{"status": "ok", "version": "..."}` |
| GET | `/api/v1/items` | every item |
| POST | `/api/v1/items` | `201` with the item; `422` for an empty or longer-than-40 name |
| GET | `/api/v1/items/{id}` | the item or `404` |

## Test / lint

```bash
swift test
swift format lint --strict --recursive --configuration .code_quality/swift-format.json Sources Tests
```

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run --rm -p 8000:8000 {{ cookiecutter.project_slug }}
```

The image builds with the Swift toolchain, links the standard library statically and runs on a slim Ubuntu as a non-root user.

## Layout

```
Package.swift             dependencies and targets
Package.resolved          locked versions
.code_quality/            swift-format.json
Sources/App/
├── entrypoint.swift      @main
├── configure.swift       PORT, host, routes; version
├── routes.swift          every route
├── Controllers/          HTTP layer
├── Services/             business rules, in actors
└── Models/               Content types
Tests/AppTests/           XCTVapor tests
```
