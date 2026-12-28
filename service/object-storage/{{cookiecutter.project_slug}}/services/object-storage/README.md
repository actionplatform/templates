# Service — object-storage

Provisions a bucket for `{{ cookiecutter.project_slug }}` and exposes it as env vars.

Provider: **{{ cookiecutter.provider }}**

```bash
./services/object-storage/up
eval "$(./services/object-storage/link)"
```

| Var | Meaning |
|-----|---------|
| `S3_ENDPOINT` | URL of the S3 API |
| `S3_BUCKET` | bucket name |
| `AWS_REGION` | bucket region |

`docker` runs MinIO and `link` also prints its `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`. With `aws-s3` the credentials come from the normal AWS chain.

With `aws-s3`, `requirements/policy.json` is the least privilege `up` needs. Attach it to the deploy role after replacing `ACCOUNT_ID`.
