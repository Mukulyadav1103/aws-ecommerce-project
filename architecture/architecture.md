## Architecture Overview

This project uses a highly available AWS architecture designed for
scalability, security, and fault tolerance.

### Traffic Flow
1. Users access the application via CloudFront over HTTPS
2. Requests are routed through an Application Load Balancer
3. EC2 instances in an Auto Scaling Group process API requests
4. Data is stored in RDS (relational) and DynamoDB (cart/session)
5. Lambda handles asynchronous order processing
6. SNS/SES sends notifications

### Security
- IAM roles with least privilege
- HTTPS using ACM
- WAF protects against common web attacks
- Private subnets for application and database layers

