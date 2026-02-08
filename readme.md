# AWS Cloud-Based E-Commerce Application

## Overview
This project demonstrates a production-ready, cloud-based e-commerce
architecture built on AWS. It focuses on scalability, security, and
high availability using managed AWS services and a stateless backend.

The goal of this project is to showcase hands-on AWS architecture,
backend design, and cloud best practices rather than building a full
consumer-facing product.

---

## Architecture Summary
The application follows a layered AWS architecture:

User → CloudFront → Application Load Balancer → EC2 (Flask API)  
→ RDS / DynamoDB → Lambda → SNS / SES

Key design principles:
- Stateless backend with Auto Scaling
- Managed databases for reliability
- Event-driven workflows
- Infrastructure security and observability

---

## Architecture Diagram (Text-Based)

```mermaid
flowchart LR
    User --> CF[CloudFront + WAF + ACM]
    CF --> ALB[Application Load Balancer]
    ALB --> ASG[EC2 Auto Scaling Group<br/>Flask API]

    ASG --> RDS[(Amazon RDS)]
    ASG --> DDB[(Amazon DynamoDB)]

    ASG --> Lambda[AWS Lambda]
    Lambda --> SNS[SNS / SES]

    ASG --> CW[CloudWatch]

