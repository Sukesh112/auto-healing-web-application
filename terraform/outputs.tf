
output "instance_id" {
  description = "EC2 Instance ID"
  value       = aws_instance.auto_healing_server.id
}

output "public_ip" {
  description = "EC2 Public IP Address"
  value       = aws_instance.auto_healing_server.public_ip
}

output "instance_type" {
  description = "EC2 Instance Type"
  value       = aws_instance.auto_healing_server.instance_type
}
