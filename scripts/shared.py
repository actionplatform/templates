"""The files every project template shares, written from `projects/_shared/` into each template.

    python scripts/shared.py --write   # copy _shared into every template
    python scripts/shared.py --check   # exit 1 when a template drifted from _shared

Shared: the four GitHub workflows (`__LANGUAGE__` becomes the language, in every CI file) and `dependabot.yml` (`__ECOSYSTEM__` becomes the language's
package ecosystem), `.gitlab-ci.yml`, `Jenkinsfile` and `bitbucket-pipelines.yml` (`__IMAGE__`
becomes the language's CI image), the post-generation hook, `.editorconfig`, `.gitattributes`, `LICENSE`,
`.gitignore` (`gitignore/common` + `gitignore/<language>`), `publish.yml` for the `library` type
(the workflow the platform dispatches with `version`, `registry` and, when a gate is skipped, `skip_gates`), and the head of `AGENTS.md` —
everything from `## Commits` to before `## Layout`, which each template writes itself.
The `empty` template gets `.editorconfig`, `.gitattributes` and the common `.gitignore` only."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "projects" / "_shared"
SLUG = "{{cookiecutter.project_slug}}"

IMAGES = {
    "python": "python:{{ cookiecutter._python_version }}",
    "node": "node:{{ cookiecutter._node_version }}",
    "go": "golang:{{ cookiecutter._go_version }}",
    "java": "maven:3-eclipse-temurin-{{ cookiecutter._java_version }}",
    "ruby": "ruby:{{ cookiecutter._ruby_version }}",
    "php": "composer:2",
    "rust": "rust:{{ cookiecutter._rust_version }}",
    "csharp": "mcr.microsoft.com/dotnet/sdk:{{ cookiecutter._dotnet_version }}",
    "elixir": "elixir:{{ cookiecutter._elixir_version }}",
    "swift": "swift:{{ cookiecutter._swift_version }}",
    "scala": "sbtscala/scala-sbt:{{ cookiecutter._sbt_image_tag }}",
}

ECOSYSTEMS = {
    "python": "pip",
    "node": "npm",
    "go": "gomod",
    "java": "maven",
    "ruby": "bundler",
    "php": "composer",
    "rust": "cargo",
    "csharp": "nuget",
    "elixir": "mix",
    "swift": "swift",
    "scala": "sbt",
}

RUNNERS = {
    "swift": "ubuntu-24.04",
}

TYPE_DEPENDABOT = {
    "desktop": [("cargo", "/src-tauri")],
}

DOCS_TYPE = [
    (
        ".github/workflows/code-quality.yml",
        "      - uses: actionplatform/ci-github/check@v1\n        with:\n",
        "          type: docs\n",
    ),
    (".gitlab-ci.yml", "variables:\n", "  AP_TYPE: docs\n"),
    ("Jenkinsfile", "apPipeline(", "type: 'docs', "),
    (
        "bitbucket-pipelines.yml",
        "          - *ap-fetch\n          - export AP_LANGUAGE=python\n",
        "          - export AP_TYPE=docs\n",
    ),
]

CI_FILES = [
    ".github/workflows/code-quality.yml",
    ".github/workflows/conventional-commit.yml",
    ".github/workflows/gitflow.yml",
    ".github/workflows/trivy.yml",
    ".github/dependabot.yml",
    ".github/pull_request_template.md",
    ".gitlab-ci.yml",
    "Jenkinsfile",
    "bitbucket-pipelines.yml",
]
LIBRARY_FILES = [".github/workflows/publish.yml"]
HOOK = "hooks/post_gen_project.py"
AGENTS_HEAD_START = "## Commits"
AGENTS_HEAD_END = "## Layout"


def templates() -> list[Path]:
    return sorted(
        p.parent
        for p in (ROOT / "projects").rglob("cookiecutter.json")
        if (p.parent / SLUG / "template-tables.toml").exists()
    )


def expected(template: Path) -> dict[Path, str]:
    data = json.loads((template / "cookiecutter.json").read_text())
    language = data.get("_language")
    stack = data.get("_stack")
    files = {
        template / SLUG / ".editorconfig": (SHARED / ".editorconfig").read_text(),
        template / SLUG / ".gitattributes": (SHARED / ".gitattributes").read_text(),
    }
    gitignore = (SHARED / "gitignore" / "common").read_text()

    if not language:
        files[template / SLUG / ".gitignore"] = gitignore

        return files

    gitignore += (SHARED / "gitignore" / language).read_text()
    extra = SHARED / "gitignore" / str(stack)

    if stack != language and extra.exists():
        gitignore += extra.read_text()

    files[template / SLUG / ".gitignore"] = gitignore
    files[template / SLUG / "LICENSE"] = (SHARED / "LICENSE").read_text()

    for rel in CI_FILES:
        text = (
            (SHARED / rel)
            .read_text()
            .replace("__IMAGE__", IMAGES[language])
            .replace("__LANGUAGE__", language)
            .replace("__ECOSYSTEM__", ECOSYSTEMS[language])
        )
        if rel == ".github/workflows/code-quality.yml" and language in RUNNERS:
            text = text.replace("runs-on: ubuntu-latest", f"runs-on: {RUNNERS[language]}")

        if stack == "mkdocs":
            text = with_docs_type(rel, text)

        if rel == ".github/dependabot.yml":
            text += dependabot_extra(data.get("_type"))

        files[template / SLUG / rel] = text

    if data.get("_type") == "library":
        for rel in LIBRARY_FILES:
            text = (SHARED / rel.split("/")[-1]).read_text().replace("__LANGUAGE__", language)

            if language == "python":
                text = text.replace(
                    "    runs-on: ubuntu-latest\n",
                    "    runs-on: ubuntu-latest\n    environment: pypi\n",
                    1,
                )

            files[template / SLUG / rel] = text

    files[template / HOOK] = (SHARED / HOOK).read_text()

    agents = template / SLUG / "AGENTS.md"

    if agents.exists():
        files[agents] = with_head(agents.read_text(), (SHARED / "AGENTS.md").read_text())

    return files


def with_docs_type(rel: str, text: str) -> str:
    """`text` with the type an MkDocs site hands to the check, after its anchor."""
    for path, anchor, line in DOCS_TYPE:
        if path != rel:
            continue

        if anchor not in text:
            sys.exit(f"_shared/{rel} lacks the anchor of the docs type: {anchor!r}")

        text = text.replace(anchor, anchor + line, 1)

    return text


def dependabot_extra(type_: str | None) -> str:
    block = (SHARED / ".github" / "dependabot-ecosystem.yml").read_text()

    return "".join(
        block.replace("__ECOSYSTEM__", ecosystem).replace("__DIRECTORY__", directory)
        for ecosystem, directory in TYPE_DEPENDABOT.get(type_, [])
    )


def with_head(current: str, head: str) -> str:
    start = current.find(AGENTS_HEAD_START)
    end = current.find(AGENTS_HEAD_END)

    if start < 0 or end < 0 or end < start:
        sys.exit(f"AGENTS.md needs a '{AGENTS_HEAD_START}' section followed by '{AGENTS_HEAD_END}'")

    return current[:start] + head + current[end:]


def main() -> None:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    drift = []

    for template in templates():
        for path, text in expected(template).items():
            if path.exists() and path.read_text() == text:
                continue

            drift.append(str(path.relative_to(ROOT)))

            if args.write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)

    if args.check and drift:
        sys.exit("drifted from projects/_shared (run scripts/shared.py --write):\n  " + "\n  ".join(drift))

    print(f"{len(drift)} file(s) {'written' if args.write else 'in sync'}" if args.write or not drift else "")


if __name__ == "__main__":
    main()
