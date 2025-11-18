import os, sys
import json
from build import sqs_methods
from build import config
from build import database

def consume(n):
    if n <= 10:
        messages = sqs_methods.receiveMessage(config.sqsConfig(), config.setQueueName(), n)
        database.writeToDatabase(messages)
    else:
        limit = 10
        while n > 10:
            messages = sqs_methods.receiveMessage(config.sqsConfig(), config.setQueueName(), limit)
            if messages is None:
                break
            database.writeToDatabase(messages)
            n = n - 10
        if messages is not None:
            messages = sqs_methods.receiveMessage(config.sqsConfig(), config.setQueueName(), n)
            database.writeToDatabase(messages)
        