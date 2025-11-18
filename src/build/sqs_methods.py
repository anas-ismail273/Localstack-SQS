import json

def createQueue(sqs, queue_name):
    response = sqs.create_queue(
        QueueName=queue_name,
        Attributes={
            "DelaySeconds": "0",
            "VisibilityTimeout": "20",  # 60 seconds
        }
    )
    print(response)


def getQueueUrl(sqs, queue_name):
    response = sqs.get_queue_url(
        QueueName=queue_name,
    )
    return response["QueueUrl"]

def sendMessage(sqs, queue_name, message):
    queue_url = getQueueUrl(sqs, queue_name)
    response = sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=json.dumps(message),
        MessageAttributes={
            "contentType": {
            "StringValue": "application/json", "DataType": "String"}
        }
    )
    return response

def deleteMessage(sqs, queue_name, receipt_handle):
    queue_url = getQueueUrl(sqs, queue_name)
    response = sqs.delete_message(
        QueueUrl=queue_url,
        ReceiptHandle=receipt_handle,
    )
    
def receiveMessage(sqs, queue_name, n):
    messages = []
    queue_url = getQueueUrl(sqs, queue_name)
    response = sqs.receive_message(
        QueueUrl=queue_url,
        MaxNumberOfMessages=n,
        WaitTimeSeconds=10,
    )

    print(f"Number of messages received: {len(response.get('Messages', []))}")
    if len(response.get('Messages', [])) == 0:
        return None
    for message in response.get("Messages", []):
        # message_body = message["Body"]
        messages.append(message)
        deleteMessage(sqs, queue_name, message['ReceiptHandle'])
        # print(f"Message body: {json.loads(message_body)}")
        # print(f"Receipt Handle: {message['ReceiptHandle']}")
    return messages

