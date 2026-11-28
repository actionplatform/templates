# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}## Install

```bash
nvm use
npm ci
```

## Run

```bash
npm run dev            # http://localhost:8000 (reloads on change)
npm run build && npm start
```

`PORT` overrides `8000`.

## Test

```bash
npm test               # Vitest calls the route handlers, no network
npm run lint
npm run format
npm run typecheck
npm run build
```

## Docker

```bash
docker build -t {{ cookiecutter.project_slug }} .
docker run --rm -p 8000:8000 {{ cookiecutter.project_slug }}
```

The image runs the standalone server (`node server.js`) as a non-root user and listens on `$PORT` (default `8000`).

## Endpoints

```
GET  /health               rewrite of /api/health
GET  /api/health           {"status": "ok", "version": "0.0.0"}
GET  /api/items            [{"id": 1, "name": "pen"}]
POST /api/items            {"name": "pen"} -> 201; 422 when the name is blank or over 40 characters
GET  /api/items/:id        404 when unknown
```

Errors share one shape: `{"error": "message"}`.

## Layout

```
app/
├── layout.tsx        root layout
├── page.tsx          landing page
└── api/              route handlers: health, items, items/[id]
lib/
├── items.ts          rules and in-memory store — replace the store
├── errors.ts         domain errors
├── http.ts           domain errors to responses
└── version.ts        VERSION
tests/                route handlers called directly
```
