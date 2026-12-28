"""Render every project template the way the platform does and check the result. The platform keeps the tables of
`template-tables.toml` in its record, so the rendered project ends without the file.

    python scripts/render.py --list            # the matrix: one line of JSON per template
    python scripts/render.py --list --changed FILE   # only the templates the listed paths touch
    python scripts/render.py --ci github OUT   # render all into OUT/<id>/sample-app
    python scripts/render.py --ci gitlab --only web/python/fastapi OUT
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parent.parent
INDEX = json.loads((ROOT / "index.json").read_text())
CI_FILES = {
    "github": [".github/workflows"],
    "gitlab": [".gitlab-ci.yml"],
    "jenkins": ["Jenkinsfile"],
    "bitbucket": ["bitbucket-pipelines.yml"],
}
CHECK_NAMES = {
    "github": {
        ".github/workflows/gitflow.yml": ["name: gitflow"],
        ".github/workflows/conventional-commit.yml": ["name: conventional-commit"],
    },
    "gitlab": {".gitlab-ci.yml": ["gitflow:", "conventional-commit:"]},
    "bitbucket": {"bitbucket-pipelines.yml": ["name: gitflow", "name: conventional-commit"]},
}
LANGUAGE_LINES = {
    "github": {
        ".github/workflows/code-quality.yml": "          language: {}",
        ".github/workflows/publish.yml": "          language: {}",
    },
    "gitlab": {".gitlab-ci.yml": "  AP_LANGUAGE: {}"},
    "jenkins": {"Jenkinsfile": "language: '{}'"},
    "bitbucket": {"bitbucket-pipelines.yml": "export AP_LANGUAGE={}"},
}
LOCKFILES = {
    "pyproject.toml": "poetry.lock",
    "package.json": "package-lock.json",
    "Cargo.toml": "Cargo.lock",
    "Gemfile": "Gemfile.lock",
    "composer.json": "composer.lock",
}
DOCS = ("README.md", "CHANGELOG.md", "LAST_VERSION", "index.json", "assets/")
LEFTOVER = re.compile(r"\{\{\s*cookiecutter\.|\{%")


def templates() -> list[dict]:
    dirs = {
        str(p.parent.relative_to(ROOT / "projects"))
        for p in (ROOT / "projects").rglob("cookiecutter.json")
    }
    ids = {p["id"] for p in INDEX["projects"]}

    if dirs != ids:
        sys.exit(f"index.json and projects/ disagree: {sorted(dirs ^ ids)}")

    return INDEX["projects"]


def touched(all_templates: list[dict], paths: list[str]) -> list[dict]:
    """The templates whose directory holds one of `paths`; every template when a path is shared."""
    ids = {t["id"] for t in all_templates}
    picked: set[str] = set()

    for path in paths:
        if path.startswith(DOCS):
            continue

        owner = next(
            (i for i in ids if path.startswith(f"projects/{i}/")),
            None,
        )

        if owner is None:
            return all_templates

        picked.add(owner)

    return [t for t in all_templates if t["id"] in picked]


def render(template: dict, ci: str, out: Path) -> Path:
    target = out / template["id"]
    target.mkdir(parents=True, exist_ok=True)
    path = Path(
        cookiecutter(
            str(ROOT),
            directory=f"projects/{template['id']}",
            no_input=True,
            output_dir=str(target),
            overwrite_if_exists=True,
            extra_context={"project_name": "Sample App", "description": "", "ci": ci},
        )
    )
    check(path, ci, template)
    (path / "template-tables.toml").unlink()

    return path


def check(project: Path, ci: str, template: dict) -> None:
    problems = []

    for file in project.rglob("*"):
        if file.is_file() and file.suffix not in {".png", ".ico", ".jar"}:
            try:
                text = file.read_text()
            except UnicodeDecodeError:
                continue

            if LEFTOVER.search(text):
                problems.append(f"unrendered cookiecutter tag in {file.relative_to(project)}")

    for provider, paths in CI_FILES.items():
        for rel in paths:
            exists = (project / rel).exists()

            if provider == ci and not exists and template["id"] != "empty":
                problems.append(f"{rel} missing for ci={ci}")

            if provider != ci and exists:
                problems.append(f"{rel} left behind for ci={ci}")

    if not (project / "template-tables.toml").exists():
        problems.append("template-tables.toml missing")
    else:
        manifest = tomllib.loads((project / "template-tables.toml").read_text())

        if manifest.get("gitflow", {}).get("protection", {}).get("enforce") is not True:
            problems.append("template-tables.toml lacks [gitflow.protection] enforce = true")

    for rel, line in LANGUAGE_LINES[ci].items():
        path = project / rel

        if path.exists() and line.format(template["language"]) not in path.read_text():
            problems.append(f"{rel} does not pass the language {template['language']}")

    for rel, names in CHECK_NAMES.get(ci, {}).items():
        path = project / rel

        if not path.exists():
            continue

        text = path.read_text()

        for line in names:
            if not re.search(rf"^\s*{re.escape(line)}\s*$", text, re.M):
                problems.append(f"{rel} does not report the check '{line}'")

    if (project / "LAST_VERSION").read_text().strip() != "0.0.0":
        problems.append("LAST_VERSION is not 0.0.0")

    for manifest, lock in LOCKFILES.items():
        for path in project.rglob(manifest):
            if "node_modules" in path.parts or "target" in path.parts:
                continue

            if not (path.parent / lock).exists():
                problems.append(f"{path.relative_to(project)} without {lock}")

    if problems:
        sys.exit(f"{template['id']}: " + "; ".join(problems))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--ci", default="github", choices=sorted(CI_FILES))
    parser.add_argument("--only")
    parser.add_argument("--changed", type=Path)
    parser.add_argument("out", nargs="?", type=Path)
    args = parser.parse_args()

    if args.list:
        listed = templates()

        if args.changed is not None:
            listed = touched(listed, args.changed.read_text().split())

        print(
            json.dumps(
                [
                    {"id": t["id"], "language": t["language"] or "none", "type": t["type"]}
                    for t in listed
                ]
            )
        )
        return

    if args.out is None:
        parser.error("out is required")

    for template in templates():
        if args.only and template["id"] != args.only:
            continue

        path = render(template, args.ci, args.out)
        print(f"{template['id']}: {path}")


if __name__ == "__main__":
    main()
