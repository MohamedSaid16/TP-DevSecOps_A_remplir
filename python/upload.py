"""Upload the sample report to the MinIO document bucket."""

from storage import BUCKET_NAME, PROJECT_ROOT, create_s3_client

REPORT_PATH = PROJECT_ROOT / "python" / "rapport.pdf"
OBJECT_KEY = "rapports/rapport.pdf"


def main() -> None:
    if not REPORT_PATH.is_file():
        raise FileNotFoundError(f"Report not found: {REPORT_PATH}")

    s3 = create_s3_client()
    s3.upload_file(str(REPORT_PATH), BUCKET_NAME, OBJECT_KEY)
    print(f"Uploaded {REPORT_PATH.name} to {BUCKET_NAME}/{OBJECT_KEY}.")


if __name__ == "__main__":
    main()