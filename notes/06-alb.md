# Application Load Balancer (ALB)

## Purpose
Distribute traffic across EC2 instances.

## Configuration
- Listener on port 443 (HTTPS)
- Target group for EC2 instances
- Health check endpoint: /health

## Benefits
- High availability
- Automatic health monitoring

## Interview Note
ALB decouples traffic management from application logic.

