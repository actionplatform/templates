# Service — mysql

Provisions a MySQL database for `{{ cookiecutter.project_slug }}` and exposes it as env vars.

Provider: **{{ cookiecutter.provider }}**

```bash
./services/mysql/up
eval "$(./services/mysql/link)"
```

| Var | Meaning |
|-----|---------|
| `DATABASE_URL` | `mysql://user:pass@host:3306/db` |

With `aws-rds`, `requirements/policy.json` is the least privilege `up` needs. Attach it to the deploy role after replacing `ACCOUNT_ID`.

With `dokploy`, `up` and `link` read `DOKPLOY_URL` and `DOKPLOY_API_KEY` (or the `AP_DOKPLOY_` names). The service lives in the Dokploy project `{{ cookiecutter.project_slug }}` (`AP_DOKPLOY_PROJECT` changes it), in the environment named `STAGE` (default `dev`), and answers only inside `dokploy-network`.
