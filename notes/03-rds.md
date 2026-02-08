# Amazon RDS

## Purpose
Store relational data such as users and orders.

## Configuration
- Engine: MySQL or PostgreSQL
- Deployed in private subnet
- Multi-AZ enabled (optional)

## Security
- No public access
- Access restricted via security groups
- Credentials stored as environment variables or Secrets Manager

## Interview Note
RDS simplifies backups, patching, and high availability.

