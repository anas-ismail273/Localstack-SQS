import sys
import argparse
from build import consume_messages
from build import database

parser = argparse.ArgumentParser()
parser.add_argument("action", help="Action to take [consume --count n | show | clear]")
parser.add_argument("--count", type=int, default=1, help="Consume n messages from queue and store it in the database")
args = parser.parse_args()


if args.action == 'show':
    database.showAllData()
elif args.action == 'clear':
    database.deleteAllData()
elif args.action == 'consume':
    if args.count > int(0):
        consume_messages.consume(int(args.count))
    else:
        print('invalid argument')
else:
    print('invalid conmmand')



