# IAM Roles and Permissions

## Purpose
Ensure secure access between AWS services using least privilege.

## IAM Roles
- EC2 Role:
  - Access DynamoDB
  - Publish SNS messages
  - Write CloudWatch logs

- Lambda Role:
  - Publish to SNS
  - Write CloudWatch logs

## Best Practices
- No hardcoded AWS credentials
- Use IAM roles attached to resources

## Interview Note
IAM roles are preferred over access keys for security and auditability.

