# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}## Run

```bash
bundle install
bin/rails db:prepare
bin/rails server    # http://localhost:3000/health
```

`PORT` overrides the port, `DATABASE_URL` the SQLite file (`tmp/<env>.sqlite3` by default), `SECRET_KEY_BASE` is required in production.

## Test / lint

```bash
bundle exec rspec
bundle exec rubocop
```

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run --rm -p 8000:8000 {{ cookiecutter.project_slug }}
```

The image runs as a non-root user, migrates the database on start and listens on `$PORT` (default `8000`). Without `SECRET_KEY_BASE` it generates a random one for the process, which is enough for an API without sessions.

## Endpoints

```
GET  /health               {"status": "ok", "version": "0.0.0"}
GET  /api/v1/items         [{"id": 1, "name": "pen"}]
POST /api/v1/items         {"name": "pen"} -> 201; 422 when the name is blank or over 40 characters; 400 on malformed JSON
GET  /api/v1/items/:id     404 when unknown
```

Errors share one shape: `{"error": "message"}`.

## Layout

```
app/
├── controllers/   HTTP only; ItemsController is the example resource
└── models/        Item: validations and persistence
config/            application, environments, routes, database, puma
db/                migrations and schema
spec/              request specs through the full Rails stack, model specs
```
