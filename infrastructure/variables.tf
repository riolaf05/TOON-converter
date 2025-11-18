variable "aws_region" {
  description = "Regione AWS dove deployare le risorse"
  type        = string
  default     = "us-east-1"
}

variable "function_name" {
  description = "Nome della Lambda function"
  type        = string
  default     = "toon-converter"
}

variable "lambda_runtime" {
  description = "Runtime Python per Lambda"
  type        = string
  default     = "python3.11"
}

variable "lambda_timeout" {
  description = "Timeout della Lambda function in secondi"
  type        = number
  default     = 30
}

variable "lambda_memory_size" {
  description = "Memoria allocata alla Lambda function in MB"
  type        = number
  default     = 128
}

variable "api_stage_name" {
  description = "Nome dello stage API Gateway"
  type        = string
  default     = "prod"
}

variable "environment" {
  description = "Ambiente di deployment (dev, staging, prod)"
  type        = string
  default     = "prod"
}

variable "tags" {
  description = "Tag da applicare alle risorse AWS"
  type        = map(string)
  default = {
    Project     = "TOON-Converter"
    ManagedBy   = "Terraform"
    Environment = "prod"
  }
}

