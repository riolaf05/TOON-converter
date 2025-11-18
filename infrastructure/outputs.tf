output "api_gateway_url" {
  description = "URL dell'API Gateway"
  value       = "https://${aws_api_gateway_rest_api.toon_api.id}.execute-api.${data.aws_region.current.name}.amazonaws.com/${var.api_stage_name}/convert"
}

output "api_gateway_id" {
  description = "ID dell'API Gateway"
  value       = aws_api_gateway_rest_api.toon_api.id
}

output "lambda_function_name" {
  description = "Nome della Lambda function"
  value       = aws_lambda_function.toon_converter.function_name
}

output "lambda_function_arn" {
  description = "ARN della Lambda function"
  value       = aws_lambda_function.toon_converter.arn
}

output "lambda_invoke_arn" {
  description = "ARN per invocare la Lambda function"
  value       = aws_lambda_function.toon_converter.invoke_arn
}

