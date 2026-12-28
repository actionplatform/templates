# Changelog

## v0.15.0 — 2026-12-28

### Features
- **services:** add redis, mysql, object storage and dokploy providers (#49)
- **automation:** add a Go automation template (#50)

### Bug Fixes
- **services:** run object storage on the maintained MinIO images (#49)

## v0.14.2 — 2026-12-28

### Bug Fixes
- pass the language and the type to CI and the Docker build (#261) (#262)

### Chores
- **platform:** remove platform.toml (#259) (#260)

## v0.14.1 — 2026-12-27

### Bug Fixes
- **docker:** build rust apps on the 1.100 images (#257)

## v0.14.0 — 2026-12-27

### Build
- **deps:** move every template to the latest versions (#254)

## v0.13.10 — 2026-12-21

### Bug Fixes
- **deps:** lock minimatch 11.0.19 under test-exclude in the react template (#250) (#251)

## v0.13.9 — 2026-12-20

### Bug Fixes
- **deps:** lock vitest 4.1.12 in node templates (#248)
- **deps:** close open Dependabot alerts in template locks (#243) (#244)

### Chores
- **platform:** declare the git deploy target (#246)

## v0.13.8 — 2026-12-20

### Bug Fixes
- **deps:** patch dependabot alerts in template locks (#240) (#241)

### Chores
- **deps:** bump quarkus.version (#239)
- **deps-dev:** bump org.apache.maven.plugins:maven-surefire-plugin (#238)
- **deps-dev:** bump the dependencies group across 1 directory with 2 updates (#223)

## v0.13.7 — 2026-12-19

### Bug Fixes
- **cloud:** render the docker cloud for any language (#233) (#234)
- **templates:** bump action_text-trix and golang.org/x/net (#235) (#236)
- align the platform.toml scope with the hosted platform (#231) (#232)

### Chores
- **platform:** declare scopes and the deploy target (#229)

## v0.13.6 — 2026-12-13

### Bug Fixes
- **django:** bump Django to 5.2.20 (#227)

### Docs
- **shared:** forbid AI references and add a PR template checklist (#224) (#225)
- **readme:** simplify the README (#221) (#222)

## v0.13.5 — 2026-12-12

### CI
- **library:** declare the pypi environment on python library publish (#218)

## v0.13.4 — 2026-12-09

### Features
- **amplify:** render nvm use from the project's runtime (#208)
- **projects:** write the pinned language version as [project] runtime (#208)

### Bug Fixes
- **workflows:** declare the skip_gates input of the dispatched publish workflows (#211) (#212)
- **expo:** bump cross-spawn to 7.1.1 (#214) (#216)
- **rails:** bump websocket-driver to 0.9.2 (#213) (#215)

### Docs
- **readme:** the runtime every template writes (#208)

## v0.13.3 — 2026-11-30

### Bug Fixes
- **ruby:** pin the rails and sinatra templates to Ruby 3.3

## v0.13.2 — 2026-11-29

### Bug Fixes
- **docker:** the overlay ships `.github/workflows/deploy.yml`, which the platform dispatches on the release tag to build the Dockerfile and push `ghcr.io/<owner>/<repo>:<version>`; before, an app on the docker target had no image to deploy (#201)

## v0.13.1 — 2026-11-29

### Documentation
- **amplify:** the IAM steps of DEPLOY.md in PowerShell, for a developer on Windows without bash (#197)

## v0.13.0 — 2026-11-29

### Features
- **templates:** ship .gitattributes and mark scripts executable (#194)

## v0.12.1 — 2026-11-29

### Bug Fixes
- **react:** build into `dist` so ap-build packages the bundle; webpack wrote `build/`, so every page 404ed on aws/lambda while the readiness check passed. The Amplify build spec now publishes `dist` too (#188)
- **amplify:** aws/amplify is excluded for the Node servers (express, fastify, nestjs, hono, nextjs): Amplify serves static sites only (#192)

# Changelog

## v0.12.0 — 2026-11-29

### Features
- **docker:** PHP, Rust and C# in the docker overlay: `build-<language>` runs `ap-build package` and `runtime-<language>` runs `/app/bootstrap` on port 8000 (PHP 8.5, Rust 1.90, .NET 10.0) (#184)

## v0.11.2 — 2026-11-29

### Features
- **templates:** add web/swift/vapor (#139)

### Bug Fixes
- **library:** Node floor 22 in library/node/npm, Node 20 is end of life (#180) (#181)

## v0.11.1 — 2026-11-29

### Bug Fixes
- **library:** keep package floors at supported LTS: Python 3.11, Node 20, Go 1.21, Java 17 (#176) (#177)

## v0.11.0 — 2026-11-29

### Features
- **templates:** add web/scala/http4s template (#148)
- **kotlin:** emit language = kotlin in platform.toml (#170)

### Chores
- **templates:** align toolchains with the CI defaults: Python 3.14, Node 26, Go 1.27, Java 25, .NET 10, Elixir 1.20, Ruby 4.0, PHP 8.5 for web templates (#167) (#173)

### CI
- **templates:** use Swift 6.4 through swiftly in the check job (#171) (#172)
- **shared:** add swift and scala support and run Swift on ubuntu-24.04

### Documentation
- **readme:** sellable README with verified badges and a quickstart

## v0.10.0 — 2026-11-28

### Features
- **templates:** add web/ruby/rails template (#132) (#153)
- **templates:** add web/csharp/aspnet (#129), web/php/slim (#81), web/php/laravel (#80) and web/rust/axum (#79)
- **templates:** add web/node/nextjs template (#130) (#136)
- **templates:** add web/elixir/phoenix (#97) (#126)
- **web:** add go/grpc template (#101)
- **templates:** add static/astro/site template (#100) (#124)
- **templates:** add web/node/express template (#128) (#134)
- **templates:** add web/python/flask template (#96) (#118)
- **worker:** add worker/python/queue template (#125)
- **templates:** add web/java/quarkus template (#92) (#114)
- **templates:** add web/node/hono template (#94) (#110)
- **templates:** add web/node/nestjs template (#93) (#109)
- **templates:** add web/go/chi template (#91) (#113)
- **templates:** add web/python/django template (#95) (#112)
- **web:** python graphql template with Strawberry and FastAPI (#104)
- **templates:** add plugin/wordpress/basic (#84) (#107)
- **templates:** desktop/tauri/app, a Tauri 2 desktop app with React and Rust (#116)
- **templates:** add cli/go/cobra released as binaries with goreleaser (#117)
- **templates:** mobile/expo/app, an Expo React Native app (#111)
- **templates:** job/python/lambda, an event-driven job on AWS Lambda with SAM (#86) (#102)

### Bug Fixes
- **tauri:** keep project name out of App.tsx so formatting is stable (#141)
- **templates:** wordpress plugins pass phpcs whatever the project name (#137) (#138)
- **templates:** mcp servers keep their format whatever the project name (#105) (#106)
- **templates:** code quality and trivy run on pushes to main (#78)
- **templates:** dependabot groups minor and patch updates and leaves majors to the template (#75) (#76)
- **templates:** refresh lockfiles past known vulnerabilities and scan rendered templates (#74)
- **templates:** react-vite welcome leaves out an empty description (#71)
- **templates:** an empty description renders no blank paragraph (#71)

### Chores
- **maven:** bump plugins, junit and kotlin in Maven templates (#145) (#157)
- **php:** bump phpunit to 10.5.67 in library/php/composer (#152) (#156)
- **go:** bump cobra to 1.10.2 in library/go/cobra (#151) (#155)
- **expo:** bump react and react-dom to 19.3.1 (#144) (#154)
- **python:** bump ruff, fastapi, uvicorn, graphql-core and pytest-asyncio (#143) (#150)

### CI
- **templates:** set up the .NET toolchain (#131)
- **dependabot:** drop composer and hold setup-swift at v2 (#160) (#161)
- **dependabot:** watch actions and manifests that parse unrendered (#149)
- **actions:** bump github actions to latest majors (#147)
- **templates:** set up elixir, swift and scala toolchains (#121) (#122)
- check only the templates a change touches (#119) (#120)

## v0.9.0 — 2026-11-25

### Features
- **templates:** stable gitflow and conventional-commit checks, host protection (#70)

## v0.8.0 — 2026-11-24

### Features
- **templates:** owner, author and licence chosen by whoever generates the project (#68)

## v0.7.0 — 2026-11-24

### Features
- **docs:** markdown knowledge repository template with an agent skill
- **web:** add mcp-remote template with OAuth bearer auth
- **job:** add python job template

### Bug Fixes
- **web:** build the mcp-remote ASGI app on first access so stdio runs without auth env

### Refactoring
- **web:** keep mcp-remote basic — one tool, no comments, typed auth servers

### Docs
- **docs:** register docs/markdown/knowledge in the catalog
- **web:** 24 templates in the structure tree
- **web:** register mcp-remote in index and catalog
- **job:** register the job type and template

### Style
- **templates:** align the shared AGENTS.md head in job and mcp-remote
- **templates:** align the commit types table in the shared AGENTS.md head

## v0.6.0 — 2026-09-27

### Bug Fixes
- **cloud/docker:** take the package's architecture from the build stage

## v0.5.0 — 2026-09-27

### Features
- **cloud/docker:** the Dockerfile names the language version

### Bug Fixes
- **templates:** put the version constants back to 0.0.0
- **templates:** ruff ^0.16 and Spring Boot 3.5.16 for the newest language versions

## v0.4.2 — 2026-09-27

### Bug Fixes
- **web/python:** fastapi ^0.141.0, starlette 1.7.0 in the fastapi and fastmcp locks

## v0.4.1 — 2026-09-19

### Bug Fixes
- **library:** one registry target; the scope's criticality picks the test registry

## v0.4.0 — 2026-09-19

### Features
- **library:** one publish.yml the platform dispatches; registry targets in platform.toml

## v0.3.0 — 2026-09-19

### Features
- **projects:** the thin templates catch up — rust integration tests and layout, a component test for react-vite
- **projects:** .editorconfig, .gitignore, LICENSE and dependabot.yml in every template
- **projects:** one pinned toolchain per template, rendered everywhere, and lockfiles

### Bug Fixes
- **rust:** Cargo.lock is committed — a library template ships the lockfile its checks passed with
- **sinatra:** gems in alphabetical order, as rubocop asks

### Refactoring
- **projects:** only linters that run stay in .code_quality
- **projects:** shared CI files, hook and AGENTS.md head come from projects/_shared

### Docs
- **projects:** the contract of each project type, and two templates brought onto it

### CI
- **templates:** render every template for each CI provider and run its own checks

## v0.2.0 — 2026-09-19

### Refactoring
- **cloud:** clouds live in plugins; one Dockerfile for the docker overlay

## v0.1.5 — 2026-09-16

### Bug Fixes
- **cloud:** aws/lambda Ruby recipe and handler — synced from apx-aws-lambda

## v0.1.4 — 2026-09-16

### Bug Fixes
- **cloud:** aws/lambda Ruby package without puma and rackup — synced from apx-aws-lambda

## v0.1.3 — 2026-09-15

### Breaking Changes
- **cloud:** aws/lambda overlay for every web language — synced from apx-aws-lambda

### Bug Fixes
- **ruby:** the health API class is HealthApi — app.rb mounts it under that name

## v0.1.2 — 2026-09-15

### Breaking Changes
- **web:** the health route is GET /health on every web template — API Gateway reserves /ping on execute-api and answers it itself

### Features
- **web:** ruby sinatra template with ping and items across five layers
- **index:** index.json is the catalog — types, stacks, frameworks and icons; index.toml, repo-level CI and lint config removed; README index with links
- **matrix:** register the six templates
- **automation:** automation/python/basic and scheduled
- **cobra:** library/go/cobra — Go CLI with Cobra
- **typer:** library/python/typer — Python CLI with Typer
- **react-vite:** web/node/react-vite — React + TypeScript + Vite + Vitest
- **fastify:** web/node/fastify — Fastify + TypeScript + Vitest

### Bug Fixes
- **go:** no trailing space in the package comment when the description is empty
- **python:** version test formatted the same for any package name
- **automation:** keep argparse call exploded so ruff format is stable for any description
- **rust:** rustfmt-clean lib.rs even with an empty description
- **kotlin:** package name derived from the slug without underscores, whatever package_name is passed

### Docs
- **index:** register web/ruby/sinatra and the ruby stack
- catalog table with icons; --directory paths under projects/

### Chores
- **templates:** every generated project starts at 0.0.0 until its first release

## v0.1.1 — 2026-09-14

### Features
- **kotlin:** Spring Boot web API template in Kotlin with the same layers, ktlint
- **java:** Spring Boot web API template with the same layers, checkstyle
- **gin:** handlers, services and models; ping and items as the example resource
- **fastapi:** layered layout — api, schemas, services, repositories, core/errors; ping and items as the example resource
- **ci:** Bitbucket Pipelines for every project template
- **projects:** record ci in platform.toml
- **projects:** drop tracked .githooks, hooks come from the CLI; pin trivy-action v0.36.0

### Bug Fixes
- **library:** version tests compare against LAST_VERSION instead of a literal

### Docs
- register web/java/spring and web/kotlin/spring in the matrix

### CI
- **trivy:** fail on findings, upload sarif only on public repositories
- **trivy:** grant actions:read so upload-sarif can report

### Chores
- **platform:** update configuration
