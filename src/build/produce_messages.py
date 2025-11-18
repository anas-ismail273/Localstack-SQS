import os, sys
import json
import uuid
import config
import sqs_methods

sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "1- Message 1")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "2- Message 2")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "3- Message 3")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "4- Message 4")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "5- Message 5")
# sending messages to the queue
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "6- Message 6")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "7- Message 7")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "8- Message 8")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "9- Message 9")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "10- Message 10")

# sending messages to the queue
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "11- Message 11")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "12- Message 12")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "13- Message 13")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "14- Message 14")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "15- Message 15")
# sending messages to the queue
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "16- Message 16")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "17- Message 17")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "18- Message 18")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "19- Message 19")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "20- Message 20")

sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "21- Message 21")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "22- Message 22")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "23- Message 23")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "24- Message 24")
sqs_methods.sendMessage(config.sqsConfig(), config.setQueueName(), "25- Message 25")