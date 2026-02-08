import boto3
from config import AWS_REGION, SNS_TOPIC_ARN

sns = boto3.client("sns", region_name=AWS_REGION)

def send_order_notification():
    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Message="New order placed"
    )

