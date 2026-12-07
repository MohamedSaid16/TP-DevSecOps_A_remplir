"""Shared configuration for the local MinIO S3 client."""

import os
from pathlib import Path

import boto3
from botocore.config import Config
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

BUCKET_NAME = os.getenv("MINIO_BUCKET_NAME", "university-documents")
ENDPOINT_URL = os.getenv("MINIO_ENDPOINT", "http://localhost:9000")


def create_s3_client():
    """Create an S3 client after verifying local MinIO credentials are set."""
    access_key = os.getenv("MINIO_ROOT_USER")
    secret_key = os.getenv("MINIO_ROOT_PASSWORD")
    missing = [
        name
        for name, value in (
            ("MINIO_ROOT_USER", access_key),
            ("MINIO_ROOT_PASSWORD", secret_key),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            "Missing required environment variable(s): "
            + ", ".join(missing)
            + ". Copy .env.example to .env and configure local credentials."
        )

    return boto3.client(
        "s3",
        endpoint_url=ENDPOINT_URL,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="us-east-1",
        config=Config(
            signature_version="s3v4",
            s3={"addressing_style": "path"},
        ),
    )
