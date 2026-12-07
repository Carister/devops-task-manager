
# --------------------------------------------------
# VPC outputs
# --------------------------------------------------

output "vpc_id" {
  description = "ID of the newly created VPC"
  value       = aws_vpc.main.id
}

output "vpc_cidr_block" {
  description = "CIDR block of the VPC"
  value       = aws_vpc.main.cidr_block
}

# --------------------------------------------------
# Networking outputs
# --------------------------------------------------

output "public_subnet_id" {
  description = "ID of the public subnet"
  value       = aws_subnet.public.id
}

output "internet_gateway_id" {
  description = "ID of the Internet Gateway"
  value       = aws_internet_gateway.main.id
}

output "public_route_table_id" {
  description = "ID of the public route table"
  value       = aws_route_table.public.id
}

# --------------------------------------------------
# Security group output
# --------------------------------------------------

output "security_group_id" {
  description = "ID of the EC2 security group"
  value       = module.security_group.id
}

# --------------------------------------------------
# Key pair output
# --------------------------------------------------

output "key_pair_name" {
  description = "Name of the registered EC2 key pair"
  value       = module.key_pair.key_pair_name
}

# --------------------------------------------------
# EC2 instance outputs
# --------------------------------------------------

output "instance_id" {
  description = "ID of the Terraform-managed EC2 instance"
  value       = aws_instance.main.id
}

output "instance_public_ip" {
  description = "Public IPv4 address of the EC2 instance"
  value       = aws_instance.main.public_ip
}

output "instance_private_ip" {
  description = "Private IPv4 address of the EC2 instance"
  value       = aws_instance.main.private_ip
}

output "instance_public_dns" {
  description = "Public DNS name of the EC2 instance"
  value       = aws_instance.main.public_dns
}
