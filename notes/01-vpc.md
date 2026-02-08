# VPC and Networking

## Purpose
Provide network isolation and secure communication between AWS services.

## Configuration
- Custom VPC with CIDR block (e.g., 10.0.0.0/16)
- Two Availability Zones for high availability
- Public Subnets:
  - Application Load Balancer
- Private Subnets:
  - EC2 instances
  - RDS database

## Key Decisions
- EC2 and RDS are placed in private subnets to prevent direct internet access
- Only the ALB is exposed publicly

## Interview Note
Private subnets reduce attack surface and enforce layered security.

