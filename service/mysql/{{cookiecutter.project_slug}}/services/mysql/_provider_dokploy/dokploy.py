"""Creates the service in Dokploy and prints its connection variables."""

import json
import os
import secrets
import shlex
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

KIND = "mysql"
ID = f"{KIND}Id"
IMAGE = "mysql:8.4"
PORT = 3306
APP = "{{ cookiecutter.project_slug }}"
NAME = f"{APP}-mysql"
SUFFIX = "mysql"
APP_NAME_LENGTH = 56
WAIT_ATTEMPTS = 60
WAIT_SECONDS = 5


def setting(key):
    value = os.environ.get(f"AP_DOKPLOY_{key}") or os.environ.get(f"DOKPLOY_{key}")

    if not value:
        sys.exit(f"dokploy: set DOKPLOY_{key} or AP_DOKPLOY_{key}")

    return value


def call(procedure, query=None, body=None):
    target = f"{setting('URL').rstrip('/')}/api/{procedure}"

    if query:
        target += "?" + urllib.parse.urlencode(query)

    request = urllib.request.Request(
        target,
        data=None if body is None else json.dumps(body).encode(),
        headers={
            "x-api-key": setting("API_KEY"),
            "accept": "application/json",
            "content-type": "application/json",
        },
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        text = response.read().decode()

    return json.loads(text) if text.strip() else None


def stage():
    return os.environ.get("STAGE") or "dev"


def project_name():
    return os.environ.get("AP_DOKPLOY_PROJECT") or APP


def named(items, name):
    return next((item for item in items or [] if item.get("name") == name), None)


def find_project():
    return named(call("project.all"), project_name())


def find_environment():
    return named((find_project() or {}).get("environments"), stage())


def find():
    found = named((find_environment() or {}).get(KIND), NAME)

    return call(f"{KIND}.one", query={ID: found[ID]}) if found else None


def ensure_environment():
    if find_project() is None:
        call("project.create", body={"name": project_name(), "description": "Managed by Action Platform"})

    environment = find_environment()

    if environment is not None:
        return environment

    body = {"name": stage(), "projectId": find_project()["projectId"], "description": f"Scope {stage()}"}

    return call("environment.create", body=body)


def server_of(environment):
    application = named(environment.get("applications"), APP)

    if application is None:
        return {}

    found = call("application.one", query={"applicationId": application["applicationId"]})

    return {"serverId": found["serverId"]} if found.get("serverId") else {}


def create():
    environment = ensure_environment()
    app_name = f"{APP}-{stage()}".lower().replace("_", "-")
    body = {
        "name": NAME,
        "appName": f"{app_name[: APP_NAME_LENGTH - len(SUFFIX) - 1].strip('-')}-{SUFFIX}",
        "dockerImage": IMAGE,
        "environmentId": environment["environmentId"],
        "description": "Managed by Action Platform",
        "databasePassword": secrets.token_hex(24),
        **server_of(environment),
        **extra(),
    }

    return call(f"{KIND}.create", body=body)


def extra():
    return {"databaseName": "{{ cookiecutter.package_name }}", "databaseUser": "app", "databaseRootPassword": secrets.token_hex(24)}


def url(record):
    password = urllib.parse.quote(record["databasePassword"], safe="")
    host = record["appName"]

    return f"mysql://app:{password}@{host}:{PORT}/{{ cookiecutter.package_name }}"


def up():
    record = find() or create()

    if record.get("applicationStatus") != "done":
        try:
            call(f"{KIND}.deploy", body={ID: record[ID]})
        except (urllib.error.URLError, TimeoutError) as error:
            print(f"dokploy: deploy still running ({error})", file=sys.stderr)

    for _ in range(WAIT_ATTEMPTS):
        record = call(f"{KIND}.one", query={ID: record[ID]})

        if record.get("applicationStatus") == "done":
            print(f"dokploy: {NAME} ready at {record['appName']}:{PORT}", file=sys.stderr)
            return

        if record.get("applicationStatus") == "error":
            break

        time.sleep(WAIT_SECONDS)

    sys.exit(f"dokploy: {NAME} is {record.get('applicationStatus')}")


def link():
    record = find()

    if record is None:
        sys.exit(f"dokploy: {NAME} does not exist in {project_name()}/{stage()}, run up first")

    print(f"export DATABASE_URL={shlex.quote(url(record))}")


if __name__ == "__main__":
    try:
        {"up": up, "link": link}[sys.argv[1]]()
    except urllib.error.HTTPError as error:
        sys.exit(f"dokploy answered {error.code}: {error.read().decode()[:500]}")
    except urllib.error.URLError as error:
        sys.exit(f"dokploy unreachable: {error.reason}")
