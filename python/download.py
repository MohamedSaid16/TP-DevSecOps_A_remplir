"""Download the sample report from the MinIO document bucket."""

from storage import BUCKET_NAME, PROJECT_ROOT, create_s3_client

OBJECT_KEY = "rapports/rapport.pdf"
DESTINATION_PATH = PROJECT_ROOT / "python" / "rapport_recupere.pdf"


def main() -> None:
    s3 = create_s3_client()
    s3.download_file(BUCKET_NAME, OBJECT_KEY, str(DESTINATION_PATH))
    print(f"Downloaded {BUCKET_NAME}/{OBJECT_KEY} to {DESTINATION_PATH}.")


if __name__ == "__main__":
    main()