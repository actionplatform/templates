# {{ cookiecutter.project_name }}

{% if cookiecutter.description %}{{ cookiecutter.description }}

{% endif %}A shell for scripts, integrations and tasks run by hand or by an external system. No scheduler, no API, no database.

## Run

```bash
go run .
go run . -name Ana     # hello, Ana
```

Exit code is `0` on success and `1` when the task fails, so a caller (cron, CI, another program) can tell.

## Test / lint

```bash
go test ./...
go vet ./...
gofmt -l .
golangci-lint run -c .code_quality/.golangci.yml
```

## Layout

```
main.go              parses flags, runs the task, prints the result
tasks/
├── hello.go         a task: a plain function, arguments in, result out
└── hello_test.go
```

A new task is a new file under `tasks/` and a call in `main.go`; keep tasks free of printing and flag parsing so they stay testable.
