# templates

The catalog Action Platform scaffolds from: cookiecutter templates for every stack, with tests, lint and CI.

## Use

```bash
pipx install cookiecutter

cookiecutter gh:actionplatform/templates --directory projects/web/python/fastapi
```

## Services

`action-platform service add <service> --provider <provider>` writes `services/<service>/` with `up` and `link`.

| Service | Providers | Exposes |
|---|---|---|
| `postgres` | `docker`, `aws-rds`, `dokploy` | `DATABASE_URL` |
| `redis` | `docker`, `aws-elasticache`, `dokploy` | `REDIS_URL` |
| `mysql` | `docker`, `aws-rds`, `dokploy` | `DATABASE_URL` |
| `object-storage` | `docker` (MinIO), `aws-s3` | `S3_ENDPOINT`, `S3_BUCKET`, `AWS_REGION` |
