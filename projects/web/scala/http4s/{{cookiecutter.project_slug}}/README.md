# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}## Run

```bash
sbt run        # http://localhost:8000/health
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
sbt test
sbt scalafmtCheckAll
```

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run --rm -p 8000:8000 {{ cookiecutter.project_slug }}
```

The image builds with sbt and runs on a JRE as a non-root user.

## Dependencies

`build.sbt.lock` pins the resolved tree. After changing `build.sbt`, run `sbt dependencyLockWrite` and commit the file.

## Layout

```
build.sbt                 dependencies and packaging
project/                  sbt version and plugins
.code_quality/            scalafmt.conf
src/main/scala/{{ cookiecutter.package_name }}/
├── Main.scala            IOApp: PORT, Ember server
├── App.scala             routes and Version
├── ItemService.scala     business rules; never imports http4s
└── Models.scala          the case classes that cross the HTTP boundary
src/test/scala/           munit-cats-effect suite
```
