#!/bin/bash
cd ..
docker-compose up -d
python ./src/build/create_queue.py
python ./src/build/produce_messages.py
