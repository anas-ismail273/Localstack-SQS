import os
import boto3

def sqsConfig():
    os.environ['LOCALSTACK_SQS_ENDPOINT_URL'] = 'http://localhost:4566'
    os.environ['AWS_ACCESS_KEY_ID'] = 'AKIAIOSFODNN7EXAMPLE'
    os.environ['AWS_SECRET_ACCESS_KEY'] = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
    os.environ['AWS_DEFAULT_REGION'] = 'us-west-2'
    
    if os.environ.get('LOCALSTACK_SQS_ENDPOINT_URL'):
        sqs = boto3.client("sqs", endpoint_url = os.environ.get('LOCALSTACK_SQS_ENDPOINT_URL'))
    else:
        sqs = boto3.client("sqs")

    return sqs

def setQueueName():
    queue_name = "messages_queue"
    return queue_name