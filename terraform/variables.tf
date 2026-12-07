
variable "aws_region" {
  description = "AWS region where Terraform will provision resources"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name used to identify project resources"
  type        = string
  default     = "devops-task-manager"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "terraform"
}

variable "vpc_cidr" {
  description = "CIDR block for the new VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  description = "CIDR block for the public subnet"
  type        = string
  default     = "10.0.1.0/24"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "ssh_allowed_cidr" {
  description = "Public IP address permitted to SSH into the instance"
  type        = string
}

variable "public_key_path" {
  description = "Path to the SSH public key on the local machine"
  type        = string
}

variable "key_pair_name" {
  description = "Name of the new EC2 key pair"
  type        = string
  default     = "devops-task-manager-terraform-key"
}
