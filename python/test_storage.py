"""Unit tests for local storage configuration."""

import os
import unittest
from unittest.mock import patch

import storage


class StorageConfigurationTests(unittest.TestCase):
    def test_client_requires_both_minio_credentials(self):
        with patch.dict(
            os.environ,
            {"MINIO_ROOT_USER": "", "MINIO_ROOT_PASSWORD": ""},
        ):
            with self.assertRaisesRegex(
                RuntimeError, "MINIO_ROOT_USER, MINIO_ROOT_PASSWORD"
            ):
                storage.create_s3_client()

    def test_client_uses_s3_path_addressing(self):
        credentials = {
            "MINIO_ROOT_USER": "test-user",
            "MINIO_ROOT_PASSWORD": "test-password",
        }
        with patch.dict(os.environ, credentials):
            with patch("storage.boto3.client") as client_factory:
                storage.create_s3_client()

        kwargs = client_factory.call_args.kwargs
        self.assertEqual(kwargs["aws_access_key_id"], "test-user")
        self.assertEqual(kwargs["aws_secret_access_key"], "test-password")
        self.assertEqual(kwargs["config"].s3["addressing_style"], "path")
        self.assertEqual(kwargs["endpoint_url"], storage.ENDPOINT_URL)


if __name__ == "__main__":
    unittest.main()
