import os, sys
import config
import sqs_methods

# Creating a localstack queue
sqs_methods.createQueue(config.sqsConfig(), config.setQueueName())
