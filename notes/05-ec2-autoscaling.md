# EC2 and Auto Scaling Group

## Purpose
Host the Flask backend API.

## Configuration
- EC2 instances launched via Launch Template
- Auto Scaling Group across multiple AZs
- User data installs dependencies and starts Flask app

## Scaling Policy
- Scale based on CPU utilization or request count

## Interview Note
Stateless services enable horizontal scaling.

