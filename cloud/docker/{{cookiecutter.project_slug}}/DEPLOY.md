# Deploy — Docker

Overlay `cloud/docker`. One image, port 8000.

```bash
docker compose up --build        # http://localhost:8000
docker build -t {{ cookiecutter.project_slug }} .
```

## Publish
{% if cookiecutter.ci == "github" %}
The platform deploys a release by publishing its image. The app's configuration, which the platform keeps, declares the target (`apps_configure`, or Settings › Deploy):

```toml
[[deploy.targets]]
name = "docker"
kind = "docker"
run_by = "github_actions"
workflow = "deploy.yml"
image = "ghcr.io/<owner>/<repo>"
```

`action-platform deploy <scope>` starts `.github/workflows/deploy.yml` on the release tag with `version` and `registry`. The workflow builds the `Dockerfile` and pushes `ghcr.io/<owner>/<repo>:<version>` with the repository's `GITHUB_TOKEN`; the platform then checks that the registry holds the tag. No registry credential reaches the platform.

The platform asks GHCR anonymously, which works for a public package. For a private one, give the target a `token` that can read packages (or set `AP_DOCKER_TOKEN`).

{% else %}
The overlay ships a publish workflow for GitHub Actions only. Build the `Dockerfile` and push `<registry>/<namespace>/<name>:<version>` from your {{ cookiecutter.ci }} pipeline, then declare the image on the `docker` target of the app's configuration on the platform (`image = "…"`) so the platform can check that the registry holds each release.

{% endif %}Run the image anywhere it can be pulled from: Dokploy, ECS, Fly, a VPS.
