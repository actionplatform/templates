"""Run `up` twice and `link` of a `dokploy` provider against a stand-in for the Dokploy API.

    python scripts/fake_dokploy.py PROJECT SERVICE
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

PROJECTS: list[dict] = []
RECORDS: dict[str, dict] = {}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return

    def do_GET(self) -> None:
        url = urlsplit(self.path)
        procedure = url.path.removeprefix("/api/")

        if procedure == "project.all":
            return self.answer(PROJECTS)

        identifier = next(iter(parse_qs(url.query).values()))[0]

        return self.answer(RECORDS[identifier])

    def do_POST(self) -> None:
        procedure = self.path.removeprefix("/api/")
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        kind, action = procedure.split(".")

        if procedure == "project.create":
            PROJECTS.append({"projectId": "p1", "name": body["name"], "environments": []})
            return self.answer({})

        if procedure == "environment.create":
            environment = {"environmentId": "e1", "name": body["name"]}
            PROJECTS[0]["environments"].append(environment)
            return self.answer(environment)

        if action == "create":
            identifier = f"{kind}1"
            record = {**body, f"{kind}Id": identifier, "appName": body["appName"] + "-abc123", "applicationStatus": "idle"}
            RECORDS[identifier] = record
            PROJECTS[0]["environments"][0].setdefault(kind, []).append({f"{kind}Id": identifier, "name": body["name"]})
            return self.answer(record)

        RECORDS[body[f"{kind}Id"]]["applicationStatus"] = "done"

        return self.answer({})

    def answer(self, payload: object) -> None:
        data = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def main() -> None:
    project, service = Path(sys.argv[1]), sys.argv[2]
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = {**os.environ, "DOKPLOY_URL": f"http://127.0.0.1:{server.server_port}", "DOKPLOY_API_KEY": "key"}
    folder = project / "services" / service

    for verb in ("up", "up"):
        subprocess.run([str(folder / verb)], env=env, check=True)

    linked = subprocess.run([str(folder / "link")], env=env, check=True, capture_output=True, text=True).stdout
    server.shutdown()

    if len(RECORDS) != 1:
        sys.exit(f"expected one service, got {len(RECORDS)}")

    record = next(iter(RECORDS.values()))

    if record["appName"] not in linked or record["databasePassword"] not in linked:
        sys.exit(f"link does not point at the service: {linked}")

    print(f"{service}: ok")


if __name__ == "__main__":
    main()
