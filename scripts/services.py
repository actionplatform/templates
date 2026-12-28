"""Render every service and provider of the catalog and check the result.

    python scripts/services.py --list
    python scripts/services.py --service redis --provider docker OUT
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parent.parent
INDEX = json.loads((ROOT / "index.json").read_text())
LEFTOVER = re.compile(r"\{\{\s*cookiecutter\.|\{%")


def services() -> list[dict]:
    listed = {s["id"]: s["providers"] for s in INDEX["services"]}
    found = {
        p.parent.name: json.loads(p.read_text())["provider"]
        for p in (ROOT / "service").glob("*/cookiecutter.json")
    }

    if listed != found:
        sys.exit(f"index.json and service/ disagree: {listed} != {found}")

    return [{"service": name, "provider": provider} for name, providers in listed.items() for provider in providers]


def render(service: str, provider: str, out: Path) -> Path:
    project = Path(
        cookiecutter(
            str(ROOT),
            directory=f"service/{service}",
            no_input=True,
            output_dir=str(out),
            overwrite_if_exists=True,
            extra_context={"project_name": "Sample App", "provider": provider},
        )
    )
    folder = project / "services" / service

    for file in folder.rglob("*"):
        if file.is_file() and LEFTOVER.search(file.read_text()):
            sys.exit(f"unrendered cookiecutter tag in {file.relative_to(project)}")

    for name in ("up", "link"):
        if not os.access(folder / name, os.X_OK):
            sys.exit(f"{service}/{provider}: {name} is missing or not executable")

    return project


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--service")
    parser.add_argument("--provider")
    parser.add_argument("out", nargs="?", type=Path)
    args = parser.parse_args()

    if args.list:
        print(json.dumps(services()))
        return

    if args.out is None:
        parser.error("out is required")

    for entry in services():
        if args.service in (None, entry["service"]) and args.provider in (None, entry["provider"]):
            print(render(entry["service"], entry["provider"], args.out / entry["service"] / entry["provider"]))


if __name__ == "__main__":
    main()
