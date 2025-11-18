# Localstack SQS

## Introduction/Explanation
In this project, I developed a commandline tool. The tool consumes messages in an AWS SQS queue, store the
results in a database, then show the results when asked.

## Project Structure
All files are located inside `src` directory
```
$ tree .
├── README.md
├── docker-compose.yml
└── src
    └── build
            └── config.py
                create_queue.py
                consume_messages.py
                produce_messages.py
                database.py
                sqs_methods.py
        commandline.py
        run.sh
        stop.sh
    
```
- `config.py:`configure the AWS configurations | configure the name of the sqs queue *(you can edit the name of the queue to be created from this script)*
- `create_queue.py:` create an sqs queue
- `consume_messages.py:` consume n messages from the sqs queue and store it in the database
- `produce_messages.py:` produce messages to the sqs queue *(you can edit the messages to be produced in the queue from this script)*
- `sqs_methods.py:` helper methods that interacts with the sqs APIs and are used by the other scripts
- `database.py:` to access | retrieve | delete from databases
- `commandline.py:` the commandline tool that will be used to consume | show | clear messages
- `run.sh:` bash script to build and setup the tool
- `stop.sh:` bash script to stop the tool

## The flow of the project
- You run the bash file `run.sh`
- The bash file runs the `docker-compose` then runs `create_queue.py` and `produce_messages.py` to create a queue and produce some messages in the queue to be consumed by the user (in this case, you are the user)
- You need to run the `commandline.py` to consume and show the messages as clarified below

## How to build and run the tool
- Docker has to be running on your machine
- You need to be in the `/src` directory
- Run the run.sh file and wait until setup finish

## How to use the tool
- You can write one of the three commands as required in the assignment:
```
$ python commandline.py consume --count n
$ python commandline.py show
$ python commandline.py clear
```
- `consume --count n`: Consume `n` messages
    Prints `n` consumed messages with message content and `MessageId`s from SQS context
- `show`: Show all consumed messages
    Prints all consumed messages with message content and `MessageId`s from SQS context
- `clear`: Clear all consumed messages from database


**No need for any database configuration as the database setup is added to the `docker-compose`**