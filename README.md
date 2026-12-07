# Local DevSecOps storage lab

This project follows the Infrastructure as Code practical assignment. It runs MinIO locally, creates a versioned S3-compatible bucket with Terraform, transfers the sample report with Python, and scans Python/Terraform in GitHub Actions.

## Prerequisites

- Docker Desktop with Docker Compose
- Terraform 1.5 or later
- Python 3.12 or later and pip
- Git

## Configure local credentials

Copy `.env.example` to `.env` and replace both placeholder credentials with strong, unique values. `.env` is ignored by Git; do not commit it. The MinIO API and console are bound to `127.0.0.1` only.

```powershell
Copy-Item .env.example .env
notepad .env
docker compose up -d
docker compose ps
```

MinIO console: <http://localhost:9001>  
MinIO S3 API: <http://localhost:9000>

## Provision the bucket

From PowerShell at the repository root, load the same credentials for Terraform:

```powershell
$minio = Get-Content .env -Raw | ConvertFrom-StringData
$env:TF_VAR_access_key = $minio.MINIO_ROOT_USER
$env:TF_VAR_secret_key = $minio.MINIO_ROOT_PASSWORD

terraform -chdir=terraform init
terraform -chdir=terraform validate
terraform -chdir=terraform plan
terraform -chdir=terraform apply
```

Review the plan before applying. The credentials are provided through environment variables, not checked-in Terraform files. Terraform state can still contain sensitive information; keep it local and protected.

## Transfer the sample report

```powershell
python -m pip install -r python/requirements.txt
python python/upload.py
python python/download.py
python -m unittest discover -s python -p "test_*.py"
```

The downloaded copy is `python/rapport_recupere.pdf` and is ignored by Git.

## Run security scans

```powershell
python -m pip install bandit checkov
bandit -r python/
checkov -d terraform/
```

GitHub Actions runs the unit tests and both scans on pushes to `main` and pull requests. Check the **Actions** tab for results. Save a screenshot of the successful workflow run and add it to the report before submitting.

## Clean up

The bucket is versioned, so remove all object versions and delete markers before destroying it:

```powershell
python python/cleanup.py
terraform -chdir=terraform destroy
docker compose down
```

`docker compose down` preserves the named `minio_data` volume. Use `docker compose down -v` only when you intentionally want to permanently delete all local MinIO data.

## Security notes

- `.env`, Terraform state, plan files, and local virtual environments are excluded from Git.
- `.env.example` contains placeholders, not usable credentials.
- This is a local educational setup, not a production deployment. Use unique secrets, TLS, a secured remote Terraform backend, least-privilege MinIO users, encryption, backups, and monitoring for a real service.
- Checkov findings must be reviewed; MinIO's local API and Terraform AWS-provider compatibility can differ from AWS cloud controls.

See [`python/rapport.md`](python/rapport.md) for the architecture summary, security results, risks, and answers to the assignment questions.
