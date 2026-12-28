# AGENTS.md

## Commits

[Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope)!: description`, in English, imperative, lowercase, no period.

| Type       | When                       | SemVer |
| ---------- | -------------------------- | ------ |
| `feat`     | new feature                | minor  |
| `fix`      | bug fix                    | patch  |
| `docs`     | documentation only         | —      |
| `style`    | formatting, no code change | —      |
| `refactor` | neither fix nor feature    | —      |
| `perf`     | performance                | patch  |
| `test`     | tests                      | —      |
| `build`    | build system, dependencies | —      |
| `ci`       | CI config and scripts      | —      |
| `chore`    | maintenance, releases      | —      |
| `revert`   | reverts a commit           | —      |

`!` after the type/scope, or a `BREAKING CHANGE:` footer, marks a major bump. One commit per concern; stage files explicitly — never `git add .`. CI enforces the format on every pull request (`conventional-commit` workflow).

## No AI references

Never mention AI or AI tools in commit messages, pull request or issue text, code, comments, documentation, templates or skills: no Claude, Claude Code, Codex, Gemini, ChatGPT, Copilot, no `Co-Authored-By` trailer for an AI, no "Generated with", no "AI-assisted" badge. CI fails a pull request whose commits break this rule.

## Branches

Git-flow, enforced by git hooks locally (`action-platform install` once per clone) and by CI on pull requests:

- Work on `<kind>/<code>[-slug]` — `action-platform branch feature 42 login`. Kinds: `feature bugfix hotfix release support chore docs refactor test ci perf`.
- Never commit on `main`, `master` or `develop`; the release tool is the only thing that does.
- `feature`/`bugfix`/… merge into `develop` (or the default branch when there is no `develop`); `release`/`hotfix` into `main` and `develop`.

## Enforced on the code host

With `[gitflow.protection] enforce = true` in the app's configuration on the platform, the platform protects `main`, `master` and `develop` on GitHub, GitLab or Bitbucket: no direct push, no force push, no deletion. Changes merge only through a pull request whose `gitflow` and `conventional-commit` checks, and the project's CI, pass. Only the platform's own identity pushes `chore(release)` commits; nobody else bypasses this, owners included.

## Layout

```
mix.exs                                  dependencies, release, `mix lint` alias
mix.lock                                 locked dependency versions; rewritten by `mix deps.update`
.credo.exs                               credo config (strict)
.formatter.exs                           mix format inputs
config/                                  compile-time config; runtime.exs reads PORT and SECRET_KEY_BASE
lib/{{ cookiecutter.package_name }}/
├── application.ex                       supervision tree
└── items.ex                             business rules and storage; never imports Phoenix
lib/{{ cookiecutter.package_name }}_web/
├── endpoint.ex                          plugs: request id, JSON parser, router
├── router.ex                            every route
└── controllers/                         HTTP: parse params, call a context, write the response
test/                                    ExUnit tests through Phoenix.ConnTest
```

A controller holds no rules; a context holds no HTTP. Add a database with `ecto_sql` when one appears; the template has none.

## Checks before a PR

```bash
mix format --check-formatted
mix credo --strict
mix test
```

## Do not

- Add settings/config modules; read env vars in `config/runtime.exs` or where they are used.
- Hardcode secrets, URLs of other environments, or account ids.
- Edit `LAST_VERSION` by hand: the release workflow writes it from the tag.
- Edit `mix.lock` by hand: change `mix.exs`, then run `mix deps.get`.
