# Lambda and SNS / SES

## Purpose
Handle asynchronous workflows such as order notifications.

## Flow
1. Order placed via Flask API
2. Lambda function triggered
3. SNS publishes notification
4. SES sends email (optional)

## Benefits
- Event-driven
- No server management

## Interview Note
Serverless functions are ideal for background processing.

