<p align="center">
  <img src="https://raw.githubusercontent.com/actionplatform/action-platform/master/docs/assets/icon.svg" alt="Action Platform" width="120">
</p>

<h1 align="center">templates</h1>

<p align="center">
  <strong>The catalog Action Platform scaffolds from: cookiecutter templates for every stack, with tests, lint and CI that pass on the first commit.</strong>
</p>

<p align="center">
  <a href="https://github.com/actionplatform/templates/releases"><img alt="release" src="https://img.shields.io/github/v/release/actionplatform/templates?style=flat-square&logo=github&label=release&color=2ea44f"></a>
  <a href="https://github.com/actionplatform/templates/actions/workflows/templates.yml"><img alt="templates" src="https://img.shields.io/github/actions/workflow/status/actionplatform/templates/templates.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=templates"></a>
</p>

---

A new service costs the same week every time: pick a layout, wire lint and tests, write CI for the host you use, pin the toolchain, add the license and agent notes. Then the next project does it slightly differently. **Templates** is the catalog Action Platform scaffolds from: 48 cookiecutter templates across 12 project types and 17 stacks, each one rendered and run through its own install, lint, format and tests in CI before it merges.

## What you get

- **Types and stacks:** `web`, `library`, `cli`, `automation`, `job`, `worker`, `docs`, `static`, `plugin`, `mobile`, `desktop` and `empty`, in Python, Go, Node, Java, Kotlin, Ruby, Rust, C#, PHP, Elixir and more — see [Projects](#projects).
- **CI for four hosts:** GitHub Actions, GitLab CI, Jenkins and Bitbucket Pipelines, picked with one variable — see [CI](#ci).
- **Deploy overlays and services:** `aws/amplify`, `docker`, and a `postgres` service — see [Clouds](#clouds) and [Services](#services); `aws/lambda` comes with its [plugin](https://github.com/actionplatform/apx-aws-lambda).
- **Every template:** `platform.toml`, `.code_quality/` with the linters that run, a pinned toolchain and its lockfile, `LAST_VERSION`, `AGENTS.md`, git-flow checks, and code that passes its own lint, format and tests on the first commit.

**Index:** [`index.json`](index.json) (the catalog, machine-readable) · [Quickstart](#quickstart) · [Projects](#projects) · [Clouds](#clouds) · [Services](#services) · [Structure](#structure) · [`index.json`](#indexjson) · [CI](#ci) · [Conventions](#conventions)

## Quickstart

```bash
pipx install cookiecutter

cookiecutter gh:actionplatform/templates --directory projects/web/python/fastapi
```

Or via the CLI:

```bash
action-platform init                        # interactive: type → stack → template → name
action-platform init web python fastapi     # direct
action-platform init web python             # default template for the stack
action-platform init web python --cloud aws/lambda
action-platform init --list                 # projects and clouds
action-platform cloud set docker            # overlay on an existing project
```

### Owner, author and licence

Every project template asks for them and defaults to nothing of anyone's: `github_owner` and `author` are empty, `source_host` is `github` (`gitlab`, `bitbucket`), `license` is `none` (`mit`, `apache-2.0`; `empty` ships no licence and has no such variable).

- `github_owner` and `source_host` fill `[source_host]` in `platform.toml`; with no owner the project has no `[source_host]` and cannot be pushed until one is set. Repository URLs, Go module paths, npm scopes, Composer vendors and Java/Kotlin packages use the owner, or `example` while there is none (`com.example.<name>`, `github.com/example/<name>`); a package segment that would start with a digit gets a leading `_` (`com._42labs.<name>`).
- `author` goes into the manifest's authors and the licence's copyright line; empty leaves the authors list empty and the copyright to the project name.
- `license`: `mit` or `apache-2.0` writes `LICENSE` and the manifest's licence field; `none` writes no `LICENSE`, no licence in `pyproject.toml` or `Cargo.toml`, and `UNLICENSED` (npm) or `proprietary` (Composer).

`action-platform init` passes `--owner`, `--author`, `--license` and `--host`.

## Projects

Under `projects/`, three levels: **type → stack → template**.

| Type | Language | Framework | Template | Description | Default |
|---|---|---|---|---|:---:|
| `web` | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/fastapi.svg" width="18" height="18" alt="fastapi"> FastAPI | [`fastapi`](projects/web/python/fastapi) | FastAPI + uvicorn + pydantic | ✓ |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/flask.svg" width="18" height="18" alt="flask"> Flask | [`flask`](projects/web/python/flask) | Flask 3 + gunicorn + pytest |  |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/mcp.svg" width="18" height="18" alt="mcp"> FastMCP | [`fastmcp`](projects/web/python/fastmcp) | MCP server over HTTP |  |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/graphql.svg" width="18" height="18" alt="graphql"> Strawberry | [`graphql`](projects/web/python/graphql) | Strawberry GraphQL + FastAPI, Dockerfile |  |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/mcp.svg" width="18" height="18" alt="mcp"> FastMCP | [`mcp-remote`](projects/web/python/mcp-remote) | Remote MCP server, OAuth bearer auth |  |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/django.svg" width="18" height="18" alt="django"> Django | [`django`](projects/web/python/django) | Django 5 + Django REST framework + pytest |  |
|  | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> go | <img src="assets/icons/gin.svg" width="18" height="18" alt="gin"> Gin | [`gin`](projects/web/go/gin) | Gin + net/http | ✓ |
|  | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> go | <img src="assets/icons/chi.svg" width="18" height="18" alt="chi"> chi | [`chi`](projects/web/go/chi) | chi + net/http |  |
|  | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> go | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> gRPC | [`grpc`](projects/web/go/grpc) | gRPC + `grpc.health.v1`, HTTP `/health` on `$PORT` |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/react.svg" width="18" height="18" alt="react"> React | [`react`](projects/web/node/react) | React + webpack + jest | ✓ |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/fastify.svg" width="18" height="18" alt="fastify"> Fastify | [`fastify`](projects/web/node/fastify) | Fastify + TypeScript + Vitest |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="node"> node | <img src="assets/icons/hono.svg" width="18" height="18" alt="hono"> Hono | [`hono`](projects/web/node/hono) | Hono API on Node with TypeScript and Vitest |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="node"> node | <img src="assets/icons/express.svg" width="18" height="18" alt="express"> Express | [`express`](projects/web/node/express) | Express 5 API with TypeScript and Vitest |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/vite.svg" width="18" height="18" alt="vite"> React + Vite | [`react-vite`](projects/web/node/react-vite) | React + TypeScript + Vite + Vitest |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/nestjs.svg" width="18" height="18" alt="nestjs"> NestJS | [`nestjs`](projects/web/node/nestjs) | NestJS + TypeScript + Jest |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="node"> node | <img src="assets/icons/nextjs.svg" width="18" height="18" alt="nextjs"> Next.js | [`nextjs`](projects/web/node/nextjs) | Next.js 15 App Router with TypeScript and Vitest |  |
|  | <img src="assets/icons/java.svg" width="18" height="18" alt="java"> java | <img src="assets/icons/spring.svg" width="18" height="18" alt="spring"> Spring Boot | [`spring`](projects/web/java/spring) | Spring Boot web API (Maven, JDK 17) | ✓ |
|  | <img src="assets/icons/java.svg" width="18" height="18" alt="java"> java | <img src="assets/icons/quarkus.svg" width="18" height="18" alt="quarkus"> Quarkus | [`quarkus`](projects/web/java/quarkus) | Quarkus REST API (Maven, JDK 25) |  |
|  | <img src="assets/icons/kotlin.svg" width="18" height="18" alt="kotlin"> kotlin | <img src="assets/icons/spring.svg" width="18" height="18" alt="spring"> Spring Boot | [`spring`](projects/web/kotlin/spring) | Spring Boot web API in Kotlin (Maven, JDK 17) | ✓ |
|  | <img src="assets/icons/ruby.svg" width="18" height="18" alt="ruby"> ruby | <img src="assets/icons/sinatra.svg" width="18" height="18" alt="sinatra"> Sinatra | [`sinatra`](projects/web/ruby/sinatra) | Sinatra + Puma + RSpec | ✓ |
|  | <img src="assets/icons/ruby.svg" width="18" height="18" alt="ruby"> ruby | <img src="assets/icons/rails.svg" width="18" height="18" alt="rails"> Rails | [`rails`](projects/web/ruby/rails) | Rails 8 API + SQLite + RSpec |  |
|  | <img src="assets/icons/rust.svg" width="18" height="18" alt="rust"> rust | <img src="assets/icons/rust.svg" width="18" height="18" alt="rust"> Axum | [`axum`](projects/web/rust/axum) | Axum + Tokio | ✓ |
|  | <img src="assets/icons/csharp.svg" width="18" height="18" alt="csharp"> csharp | <img src="assets/icons/dotnet.svg" width="18" height="18" alt="dotnet"> ASP.NET Core | [`aspnet`](projects/web/csharp/aspnet) | ASP.NET Core Minimal API (.NET 10) + xUnit | ✓ |
|  | <img src="assets/icons/php.svg" width="18" height="18" alt="php"> php | <img src="assets/icons/laravel.svg" width="18" height="18" alt="laravel"> Laravel | [`laravel`](projects/web/php/laravel) | Laravel 12 API-only + SQLite + PHPUnit | ✓ |
|  | <img src="assets/icons/php.svg" width="18" height="18" alt="php"> php | <img src="assets/icons/php.svg" width="18" height="18" alt="php"> Slim | [`slim`](projects/web/php/slim) | Slim 4 + PHPUnit + SQLite |  |
|  | <img src="assets/icons/elixir.svg" width="18" height="18" alt="elixir"> elixir | <img src="assets/icons/phoenix.svg" width="18" height="18" alt="phoenix"> Phoenix | [`phoenix`](projects/web/elixir/phoenix) | Phoenix API + ExUnit + Credo | ✓ |
|  | <img src="assets/icons/scala.svg" width="18" height="18" alt="scala"> scala | <img src="assets/icons/http4s.svg" width="18" height="18" alt="http4s"> http4s | [`http4s`](projects/web/scala/http4s) | http4s + cats-effect + munit | ✓ |
|  | <img src="assets/icons/swift.svg" width="18" height="18" alt="swift"> swift | <img src="assets/icons/vapor.svg" width="18" height="18" alt="vapor"> Vapor | [`vapor`](projects/web/swift/vapor) | Vapor 4 + XCTVapor | ✓ |
| `library` | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/poetry.svg" width="18" height="18" alt="poetry"> Poetry | [`poetry`](projects/library/python/poetry) | Poetry package | ✓ |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> Typer | [`typer`](projects/library/python/typer) | Python CLI with Typer |  |
|  | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> go | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> Go module | [`module`](projects/library/go/module) | Go module | ✓ |
|  | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> go | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> Cobra | [`cobra`](projects/library/go/cobra) | Go CLI with Cobra |  |
|  | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/npm.svg" width="18" height="18" alt="npm"> npm | [`npm`](projects/library/node/npm) | npm package + TypeScript | ✓ |
|  | <img src="assets/icons/php.svg" width="18" height="18" alt="php"> php | <img src="assets/icons/composer.svg" width="18" height="18" alt="composer"> Composer | [`composer`](projects/library/php/composer) | Composer package | ✓ |
|  | <img src="assets/icons/java.svg" width="18" height="18" alt="java"> java | <img src="assets/icons/maven.svg" width="18" height="18" alt="maven"> Maven | [`maven`](projects/library/java/maven) | Maven artifact | ✓ |
|  | <img src="assets/icons/rust.svg" width="18" height="18" alt="rust"> rust | <img src="assets/icons/rust.svg" width="18" height="18" alt="rust"> Cargo | [`cargo`](projects/library/rust/cargo) | Cargo crate | ✓ |
| `cli` | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> go | <img src="assets/icons/go.svg" width="18" height="18" alt="go"> Cobra | [`cobra`](projects/cli/go/cobra) | Go CLI released as binaries with GoReleaser | ✓ |
| `automation` | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> argparse | [`basic`](projects/automation/python/basic) | Simple Python automation: `python -m app` | ✓ |
|  | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> argparse | [`scheduled`](projects/automation/python/scheduled) | Scheduled Python jobs: `python -m app run <job>` |  |
| `job` | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> argparse | [`basic`](projects/job/python/basic) | Python job: runs once, exits with a status code | ✓ |
| `job` | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/aws.svg" width="18" height="18" alt="aws-sam"> aws-sam | [`lambda`](projects/job/python/lambda) | Python job on AWS Lambda: an event handler deployed with SAM | |
| `worker` | <img src="assets/icons/python.svg" width="18" height="18" alt="python"> python | <img src="assets/icons/redis.svg" width="18" height="18" alt="redis"> Redis | [`queue`](projects/worker/python/queue) | Python queue worker: Redis consumer with handlers, graceful shutdown and a health probe | ✓ |
| `docs` | mkdocs | <img src="assets/icons/mkdocs.svg" width="18" height="18" alt="mkdocs"> MkDocs Material | [`material`](projects/docs/mkdocs/material) | MkDocs Material site | ✓ |
|  | <img src="assets/icons/markdown.svg" width="18" height="18" alt="markdown"> markdown | <img src="assets/icons/markdown.svg" width="18" height="18" alt="markdown"> Markdown | [`knowledge`](projects/docs/markdown/knowledge) | Markdown pages + `AGENTS.md`/`CLAUDE.md` + an example agent skill; checks links and format, no build | ✓ |
| `static` | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/astro.svg" width="18" height="18" alt="astro"> Astro | [`site`](projects/static/astro/site) | Astro landing page + blog content collection, Vitest, nginx image | ✓ |
| `plugin` | chrome | <img src="assets/icons/chrome.svg" width="18" height="18" alt="chrome"> Manifest V3 | [`vanilla`](projects/plugin/chrome/vanilla) | Chrome extension, no bundler | ✓ |
|  | wordpress | <img src="assets/icons/wordpress.svg" width="18" height="18" alt="wordpress"> WordPress plugin | [`basic`](projects/plugin/wordpress/basic) | WordPress plugin: Settings API page, WPCS, phpstan, PHPUnit + Brain Monkey, zip build | ✓ |
| `mobile` | <img src="assets/icons/nodejs.svg" width="18" height="18" alt="nodejs"> node | <img src="assets/icons/expo.svg" width="18" height="18" alt="expo"> Expo | [`app`](projects/mobile/expo/app) | Expo + React Native + TypeScript, expo-router, Jest | ✓ |
| `desktop` | <img src="assets/icons/tauri.svg" width="18" height="18" alt="tauri"> tauri | <img src="assets/icons/react.svg" width="18" height="18" alt="react"> Tauri 2 | [`app`](projects/desktop/tauri/app) | Tauri 2 with React, TypeScript, Vite and a Rust backend | ✓ |
| `empty` | — | — | [`empty`](projects/empty) | Only `platform.toml` + `.code_quality/` |  |

`action-platform init <type> <stack>` picks the default template of the pair; name the third part to pick another (`init web node fastify`). `plugin` stack is the **host system** — it imposes the language.

### What a template of each type must provide

The contract a template honours so the platform can build, check and run every project the same way — `ap-build install/build/test/lint/start` from the [build images](https://github.com/actionplatform/images-base), `check.sh` from ci-scripts, the cloud overlays. A new template is accepted when it meets its row and passes `scripts/render.py` + its own checks in CI.

| Type | Must provide | Checked by |
|---|---|---|
| `web` | serves HTTP on `$PORT` (the platform sets it; default `8000` locally) and answers `GET /health`; `ap-build start` runs it — the language default or `[build] start` in `platform.toml` (the two React templates serve their static bundle with `serve`); tests for the HTTP contract and for the rules behind it | `check.sh`, the Lambda Web Adapter's readiness check on `/health` |
| `library` | a public API with a version constant the release writes (`__version__`, `const Version`, `VERSION`…), unit tests for every public function, an install line in the README (`pip install`, `npm i`, `cargo add`, `go get`…); `publish.yml` from `_shared` — the platform dispatches it with `version` and `registry` when a release is deployed to a scope, and with `skip_gates` (declared, empty by default) when the deploy skips a gate the target lists in `gates`: a job that checks against an outside service is named like the gate and carries `if: ${{ !contains(inputs.skip_gates, '<gate>') }}`; the pipeline publishes with its own credentials; python and node declare one registry target in `platform.toml`; the scope's criticality picks TestPyPI / the npm `next` tag (`test`) or the registry itself | `check.sh`, `publish.sh` |
| `cli` | a root command with subcommands and a `version` command that prints version, commit and build date, injected by ldflags at release time (never written in source); a release config that builds linux, darwin and windows on amd64 and arm64, packs archives, writes checksums and a changelog (`.goreleaser.yaml`); with `ci = "github"` a `release.yml` that runs it on `v*` tags — the platform releases by tagging, other hosts keep the config and run it from their pipeline; unit tests per command, an install section in the README (download, verify, `go install`) | `check.sh`, `goreleaser check` |
| `automation` | an entrypoint the scheduler calls (`python -m app`, a `main`), one module per task, tests per task, no long-lived server | `check.sh` |
| `job` | an entrypoint that runs once and exits with a status code (`python -m app`), logs to stdout, config from the environment, tests per task; no server | `check.sh` |
| `worker` | a long-running consumer (`python -m app`): reads a queue through a pluggable backend, dispatches to named handlers, finishes the in-flight message and exits `0` on `SIGTERM`/`SIGINT`, answers `GET /health` on `$PORT`, config from the environment, a `Dockerfile`, tests for the loop, the backends and the shutdown | `check.sh`, the health probe on `/health` |
| `docs` | `docs/` of Markdown pages; with `mkdocs.yml` it builds with `mkdocs build --strict` (`mkdocs/material`), without it the language's checks run (`markdown/knowledge`: Prettier format + remark link check through npm) | `check.sh` (docs type) |
| `static` | `npm run build` writes the site to `dist/` (plain files, no server needed); an optional `Dockerfile` serves `dist/` with nginx on `$PORT` and answers `GET /health` with `200`; tests for the code behind the pages | `check.sh` |
| `plugin` | the host's manifest and build, tests where the host allows them | `check.sh` |
| `mobile` | an Expo app (`app.json` with name, slug, scheme and bundle id; `eas.json` with development, preview and production profiles, no secrets), at least two screens, tests that render them and the navigation between them, `npm run lint` covering eslint, Prettier and `tsc --noEmit`; no native folders committed | `check.sh` (`npm run lint`, `npm test`), `npx expo-doctor` |
| `desktop` | a Rust backend with at least one `#[tauri::command]` and `cargo test`s, a frontend that calls it through a single typed wrapper and Vitest tests with `@tauri-apps/api` mocked, both lockfiles (`package-lock.json`, `src-tauri/Cargo.lock`), `.github/workflows/release.yml` that builds the macOS, Linux and Windows bundles with `tauri-action` on a `v*` tag using only `GITHUB_TOKEN` (signing secrets optional); `check.sh` runs the npm side, the Rust side (`fmt`, `clippy`, `test`) runs in `rust.yml` because it needs the Tauri system libraries | `check.sh`, `rust.yml` |
| `empty` | `platform.toml`, `LAST_VERSION`, `.code_quality/` — nothing else | render only |

Every type: `platform.toml`, `LAST_VERSION = 0.0.0`, `.code_quality/` with the linters that run, the shared files (CI for the four providers, `.editorconfig`, `.gitignore`, `LICENSE`, `AGENTS.md`), a pinned toolchain and its lockfile, a `README` with Run / Test / Layout sections, and code that passes its own lint, format and tests on the first commit.

## Clouds

Under `cloud/`, deploy overlays applied **on top** of a generated project. Projects stay cloud-agnostic; the overlay adds only deploy files and sets its deploy target in `platform.toml`. The contract every `web` project honours — **serve HTTP on `$PORT`** — is what lets one overlay deploy every language: the build is `ap-build package` (from [images-base](https://github.com/actionplatform/images-base)), no per-language files.

| Cloud | Types | Languages | Adds |
|---|---|---|---|
| <img src="assets/icons/aws.svg" width="18" height="18" alt="aws"> [`aws/amplify`](cloud/aws/amplify) | web | node | `amplify.yml`, `customHttp.yml`, deploy workflow (start job + wait) |
| <img src="assets/icons/docker.svg" width="18" height="18" alt="docker"> [`docker`](cloud/docker) | web | python, node, go, java, kotlin, ruby, php, rust, csharp | `Dockerfile` (build image → runtime image), `docker-compose.yml`, `.dockerignore`, publish workflow (build + push to GHCR, dispatched on the release tag with `version`, `registry` and `skip_gates`) |

`aws/lambda` is for `web` projects: it runs the app as an HTTP server behind the Lambda Web Adapter. A job that is itself a Lambda handler (EventBridge schedule, SQS) is its own template, [`job/python/lambda`](projects/job/python/lambda), with a SAM `template.yaml` and no overlay.

Clouds that need a deploy target come as plugins and bring their overlay with them: `aws/lambda` lives in [apx-aws-lambda](https://github.com/actionplatform/apx-aws-lambda) and shows in the matrix through the plugin.

AWS overlays ship `requirements/` — `trust.json` (GitHub OIDC for the repo) and `policy.json` (least privilege the deploy role needs). `DEPLOY.md` shows the two `aws iam` commands to create the role.

Convention: every `web/python/*` template exposes `app.create_app()` — the Lambda handler, uvicorn and tests build the app through it. MCP servers are `web` too (`web/python/fastmcp`).

## Services

Under `service/`, application dependencies. Each adds `services/<name>/` to the project with an `up` script (provision), a `link` script (prints env vars) and the provider's files. Pick the provider with `provider=`.

| Service | Providers | Exposes |
|---|---|---|
| <img src="assets/icons/postgresql.svg" width="18" height="18" alt="postgresql"> [`postgres`](service/postgres) | docker, aws-rds | `DATABASE_URL` |

```bash
action-platform service add postgres --provider docker
eval "$(./services/postgres/link)"
```

## Structure

```
templates/
├── index.json            the catalog: types, stacks, projects, clouds, services — read by the CLI, the API and the web app
├── projects/             <type>/<stack>/<template> — 48 templates, see the catalog above
│   └── _shared/          CI files, hook and AGENTS.md head copied into every template (scripts/shared.py)
├── cloud/                aws/amplify · docker (aws/lambda comes with its plugin)
├── service/              postgres
├── scripts/              render.py (validation), shared.py (shared files)
└── assets/icons/
```

Each leaf is an independent cookiecutter template with its own `cookiecutter.json` and an entry in `index.json`. Select it with `--directory projects/<type>/<stack>/<template>` or `--directory cloud/<name>`.

## `index.json`

The one source of truth for the catalog. Every entry has an `id` that is also its path under `projects/`, `cloud/` or `service/`; icons are paths under `assets/`.

```json
{
  "types":  [{ "id": "web", "label": "Web application", "description": "…" }],
  "stacks": [{ "id": "python", "label": "Python", "icon": "assets/icons/python.svg" }],
  "projects": [
    { "id": "web/python/fastapi", "type": "web", "stack": "python", "template": "fastapi",
      "framework": "FastAPI", "language": "python", "description": "…", "default": true,
      "icons": { "language": "assets/icons/python.svg", "framework": "assets/icons/fastapi.svg" } }
  ],
  "clouds":   [{ "id": "docker", "types": ["web"], "languages": ["python"], "icon": "…", "description": "…" }],
  "services": [{ "id": "postgres", "providers": ["docker", "aws-rds"], "icon": "…", "description": "…" }]
}
```

The CLI reads it from its clone; the API fetches it raw from this repository (`ACTION_PLATFORM_TEMPLATES_INDEX`, refreshed every ten minutes) so a merged template shows up without a redeploy; the web app renders what the API answers. One `default: true` per type and stack. A cloud entry may carry `excludes`, a list of `{ "template": "web/node/express", "reason": "…" }`: the platform does not offer that cloud for the template and shows the reason (`aws/amplify` excludes the Node servers).

## CI

Every template (except `empty`) ships config for four CI providers. Pick one with the `ci` variable; the post-gen hook removes the others.

| `ci` | File |
|---|---|
| <img src="assets/icons/github.svg" width="18" height="18" alt="github"> `github` | `.github/workflows/code-quality.yml` |
| <img src="assets/icons/gitlab.svg" width="18" height="18" alt="gitlab"> `gitlab` | `.gitlab-ci.yml` |
| <img src="assets/icons/jenkins.svg" width="18" height="18" alt="jenkins"> `jenkins` | `Jenkinsfile` |
| <img src="assets/icons/bitbucket.svg" width="18" height="18" alt="bitbucket"> `bitbucket` | `bitbucket-pipelines.yml` |

```bash
cookiecutter gh:actionplatform/templates --directory projects/web/python/fastapi ci=gitlab
```

All four call the same scripts from [ci-scripts](https://github.com/actionplatform/ci-scripts) through [ci-github](https://github.com/actionplatform/ci-github) (composite actions), [ci-gitlab](https://github.com/actionplatform/ci-gitlab) (`include: remote`), [ci-jenkins](https://github.com/actionplatform/ci-jenkins) (shared library) and [ci-bitbucket](https://github.com/actionplatform/ci-bitbucket) (a self-contained `bitbucket-pipelines.yml`, since Pipelines cannot include a remote file).

### Checks the code host requires

The platform requires two checks on pull requests into `main`, `master` and `develop`; every template reports them under these exact names:

| `ci` | `gitflow` | `conventional-commit` |
|---|---|---|
| `github` | job `gitflow` in `gitflow.yml` | job `conventional-commit` in `conventional-commit.yml` |
| `gitlab` | job `gitflow` | job `conventional-commit` |
| `bitbucket` | step `gitflow` | step `conventional-commit` |
| `jenkins` | reports its own context | reports its own context |

Every `platform.toml` carries

```toml
[gitflow.protection]
enforce = true
```

which tells the platform to protect `main`, `master` and `develop` on the code host: no direct push, no force push, no deletion, merges only through a pull request whose checks pass. `branches` is optional and omitted, so the protected branches follow the project's git-flow. Run `action-platform install` once per clone for the local hooks.

### Dependabot on this repository

`.github/dependabot.yml` keeps the templates current, weekly. GitHub Actions (this repository's workflows, `projects/_shared`, and the templates with their own workflows) are grouped into one pull request, majors included. `npm`, `maven` and `nuget` cover every template manifest under `projects/` and group minor and patch updates, ignoring majors. Directories use `*` for the `{{cookiecutter.project_slug}}` segment because `{{` is glob syntax.

Dependabot reads the manifests as they are in the repository, so the ones that are not valid until rendered cannot be watched: `pip` (`pyproject.toml`), `cargo` (`Cargo.toml`), `gomod` (`go.mod`), `bundler` (`Gemfile`), `mix` (`mix.exs`) and `composer` (the PHP constraint in `composer.json` is `{{ cookiecutter._php_version }}`) hold Jinja and fail to parse. Those templates are updated by hand and the generated project gets its own `dependabot.yml`. A Dependabot pull request touching `projects/_shared` or a manifest needs `python scripts/shared.py --write` and a regenerated lockfile (see Conventions) before it passes.

## Shared files

`projects/_shared/` is the single source of what every template carries unchanged: the four GitHub workflows and `dependabot.yml` (`__ECOSYSTEM__` becomes the language's package ecosystem), `.gitlab-ci.yml`, `Jenkinsfile` and `bitbucket-pipelines.yml` (`__IMAGE__` becomes the language's CI image), the post-generation hook (which also drops `LICENSE` when `license` is `none`), `.editorconfig`, `LICENSE` (MIT or Apache-2.0 by `license`, author and year rendered), `.gitignore` (`gitignore/common` + `gitignore/<language>`) and the head of `AGENTS.md` (Commits and Branches — each template writes Layout onwards). `empty` gets `.editorconfig` and the common `.gitignore`. Edit them there, then:

```bash
python scripts/shared.py --write    # copies into every template
python scripts/shared.py --check    # CI: fails on a template that drifted
```

## Validation

`.github/workflows/templates.yml` runs on every pull request: `scripts/render.py` renders every template for each of the four CI providers and fails on an unrendered tag, a CI file left behind or a `LAST_VERSION` other than `0.0.0`; then one job per template runs the same `setup.sh` and `check.sh` from ci-scripts that the generated project's own CI runs — install, lint, format, tests. A template that does not pass its own checks does not merge.

```bash
pip install cookiecutter
python scripts/render.py --ci github out      # every template into out/<id>/sample-app
python scripts/render.py --list               # the matrix
```

## Conventions

- Every template ships `platform.toml` so the project works with `action-platform release` and `deploy` out of the box.
- Every template ships `.code_quality/` with the stack's lint/format config, `.editorconfig`, `.gitignore`, the chosen `LICENSE` (none by default) and, for GitHub, `dependabot.yml` (weekly, actions + the language's ecosystem) — all from `projects/_shared/`. A template whose code reads environment variables ships `.env.example` naming them.
- One toolchain per template, pinned as a private variable in `cookiecutter.json` (`_python_version` 3.14, `_node_version` 26, `_go_version` 1.27, `_java_version` 25, `_dotnet_version` 10.0, `_elixir_version` 1.20, `_ruby_version` 3.3, `_php_version` 8.5, `_rust_version` 1.80 — the defaults of the CI repos; a library keeps a supported-LTS floor instead: `_python_floor` 3.11, `_node_floor` 22, `_go_floor` 1.21, `_java_floor` 17, PHP 8.2, while its version files and `toolchain` line stay on the defaults) and rendered into the toolchain file the CI reads (`.python-version`, `.nvmrc`, `go.mod`, `.java-version`, `.ruby-version`, `global.json`, `rust-toolchain.toml`), the CI images of `.gitlab-ci.yml`, `Jenkinsfile` and `bitbucket-pipelines.yml`, the linter's target, and for Python, Node and Ruby `[project] runtime` in `platform.toml` (`python3.14`, `nodejs26.x`, `ruby3.3`), which the deploy overlays render (aws/amplify's `nvm use`). The `desktop` template pins `_rust_version` 1.94 (Tauri 2 needs Rust 1.92+). Changing a version is a change to the template, validated by its CI.
- Every template with a package manager ships its lockfile (`poetry.lock`, `package-lock.json`, `go.sum`, `Cargo.lock`, `Gemfile.lock`, `composer.lock`); a generated project installs the same versions the template was validated with. Bumping a dependency means regenerating the lockfile: render the template (`scripts/render.py`), run the package manager's lock command in the output and copy the file back, with the project name turned back into `{{ cookiecutter.project_slug }}` where it appears.
- Git-flow and Conventional Commits are enforced by git hooks the CLI installs into `.git/hooks` (`action-platform install`, once per clone; `init`, `branch` and `push` do it too) and by the `gitflow` and `conventional-commit` CI checks on pull requests. Hooks are not versioned in the project.
- Each stack has exactly one template with `default = true`.
- Variables are declared in `cookiecutter.json`; keep defaults sensible.

## How it fits in Action Platform

These templates are what [Action Platform](https://github.com/actionplatform/action-platform) scaffolds from: `action-platform init` and the web app's *new app* read [`index.json`](index.json) from this repository, so a merged template shows up without a redeploy. The generated CI calls [ci-scripts](https://github.com/actionplatform/ci-scripts) through [ci-github](https://github.com/actionplatform/ci-github), [ci-gitlab](https://github.com/actionplatform/ci-gitlab), [ci-jenkins](https://github.com/actionplatform/ci-jenkins) and [ci-bitbucket](https://github.com/actionplatform/ci-bitbucket); the build and runtime images are [images-base](https://github.com/actionplatform/images-base). Your organization can also add any git repository of its own as a template source, next to this one.

## Contributing

Read [CONTRIBUTING.md](https://github.com/actionplatform/action-platform/blob/master/CONTRIBUTING.md) in the main repository first — git-flow branches, Conventional Commits, one pull request per change. A new template is accepted when it meets its row of the contract above and passes `scripts/render.py` and its own checks in CI. Vulnerabilities go through [SECURITY.md](https://github.com/actionplatform/action-platform/blob/master/SECURITY.md), never through a public issue.
