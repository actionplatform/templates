terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
  }
}

provider "aws" {
  region = var.region
}

resource "random_password" "auth" {
  length  = 32
  special = false
}

resource "aws_elasticache_replication_group" "this" {
  replication_group_id       = trimsuffix(substr("${var.project}-${var.stage}", 0, 40), "-")
  description                = "Redis of ${var.project} (${var.stage})"
  engine                     = "redis"
  engine_version             = "7.1"
  node_type                  = var.node_type
  num_cache_clusters         = 1
  port                       = 6379
  at_rest_encryption_enabled = true
  transit_encryption_enabled = true
  auth_token                 = random_password.auth.result
  security_group_ids         = var.security_group_ids
  subnet_group_name          = var.subnet_group_name

  tags = {
    Project     = var.project
    Environment = var.stage
    ManagedBy   = "terraform"
  }
}

resource "aws_ssm_parameter" "redis_url" {
  name  = "/${var.project}/${var.stage}/REDIS_URL"
  type  = "SecureString"
  value = "rediss://:${random_password.auth.result}@${aws_elasticache_replication_group.this.primary_endpoint_address}:6379/0"
}
