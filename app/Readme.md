## Backend Application

This Flask application serves as the backend API for the AWS-based
e-commerce platform.

### Responsibilities
- Handle product and order APIs
- Store cart data in DynamoDB
- Persist order data in RDS
- Trigger SNS notifications via Lambda
- Expose health endpoint for ALB

### Deployment
The application is deployed on EC2 instances in an Auto Scaling Group
behind an Application Load Balancer.

