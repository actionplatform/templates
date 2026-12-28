terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = var.region
}

data "aws_caller_identity" "current" {}

resource "aws_s3_bucket" "this" {
  bucket = "${var.project}-${var.stage}-${data.aws_caller_identity.current.account_id}"

  tags = {
    Project     = var.project
    Environment = var.stage
    ManagedBy   = "terraform"
  }
}

resource "aws_s3_bucket_public_access_block" "this" {
  bucket                  = aws_s3_bucket.this.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_ssm_parameter" "bucket" {
  name  = "/${var.project}/${var.stage}/S3_BUCKET"
  type  = "String"
  value = aws_s3_bucket.this.bucket
}

output "bucket" {
  value = aws_s3_bucket.this.bucket
}
