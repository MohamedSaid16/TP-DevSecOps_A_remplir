"""Permanently remove every object version from the MinIO document bucket."""

from storage import BUCKET_NAME, create_s3_client


def main() -> None:
    s3 = create_s3_client()
    paginator = s3.get_paginator("list_object_versions")
    deleted_count = 0

    for page in paginator.paginate(Bucket=BUCKET_NAME):
        objects = [
            {"Key": item["Key"], "VersionId": item["VersionId"]}
            for item in page.get("Versions", []) + page.get("DeleteMarkers", [])
        ]
        if not objects:
            continue

        response = s3.delete_objects(
            Bucket=BUCKET_NAME,
            Delete={"Objects": objects, "Quiet": True},
        )
        errors = response.get("Errors", [])
        if errors:
            failed_keys = ", ".join(
                f"{item.get('Key', '<unknown>')} ({item.get('Code', 'unknown error')})"
                for item in errors
            )
            raise RuntimeError(f"Failed to delete some bucket objects: {failed_keys}")
        deleted_count += len(objects)

    print(f"Removed {deleted_count} object version(s) from {BUCKET_NAME}.")


if __name__ == "__main__":
    main()