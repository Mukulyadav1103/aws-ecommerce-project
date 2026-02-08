import os

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

RDS_ENDPOINT = os.getenv("RDS_ENDPOINT")
RDS_DB = os.getenv("RDS_DB")
RDS_USER = os.getenv("RDS_USER")
RDS_PASSWORD = os.getenv("RDS_PASSWORD")

DYNAMODB_TABLE = os.getenv("DYNAMODB_TABLE")
SNS_TOPIC_ARN = os.getenv("SNS_TOPIC_ARN")

