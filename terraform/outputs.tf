output "bucket_name" {
  description = "Name of the provisioned document bucket."
  value       = aws_s3_bucket.university.bucket
}

output "storage_endpoint" {
  description = "Local MinIO S3 API endpoint."
  value       = "http://localhost:9000"
}