variable "bucket_name" {
  description = "Name of the bucket for university documents."
  type        = string
  default     = "university-documents"

  validation {
    condition     = length(var.bucket_name) >= 3 && length(var.bucket_name) <= 63
    error_message = "The bucket name must be between 3 and 63 characters."
  }
}

variable "access_key" {
  description = "MinIO access key, supplied through TF_VAR_access_key."
  type        = string
  sensitive   = true
  nullable    = false
}

variable "secret_key" {
  description = "MinIO secret key, supplied through TF_VAR_secret_key."
  type        = string
  sensitive   = true
  nullable    = false
}