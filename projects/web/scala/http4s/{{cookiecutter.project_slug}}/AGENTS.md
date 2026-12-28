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
build.sbt                              dependencies, scalac options, packaging
project/                               sbt version and plugins (scalafmt, native-packager, dependency-lock)
build.sbt.lock                         locked dependency tree, rewritten by `sbt dependencyLockWrite`
.code_quality/scalafmt.conf            formatter config
src/main/scala/{{ cookiecutter.package_name }}/
├── Main.scala                         IOApp: PORT, Ember server
├── App.scala                          routes and Version
├── ItemService.scala                  business rules; never imports http4s
└── Models.scala                       the case classes that cross the HTTP boundary
src/test/scala/{{ cookiecutter.package_name }}/AppSuite.scala
```

A route parses the request, calls a service and writes the response. A service returns `Either[ItemError, A]`; `App` translates it to a status. Add a `repository` when a database or an external API appears.

## Checks before a PR

```bash
sbt scalafmtCheckAll
sbt test
```

## Do not

- Add settings/config modules; read env vars where they are used.
- Hardcode secrets, URLs of other environments, or account ids.
- Edit `LAST_VERSION` by hand: the release workflow writes it from the tag.
- Edit `build.sbt.lock` by hand: change `build.sbt`, then run `sbt dependencyLockWrite`.
