import pymongo

myclient = pymongo.MongoClient("mongodb://localhost:27017/")
mydb = myclient["messages_database"]
collection = mydb["messages"]

def showAllData():
    result = collection.find()
    for message in result:
        output = {
            "MessageId": message['MessageId'],
            "Content": message['Body'] 
        }
        print(output)

def writeToDatabase(messages):
    for message in messages:
        collection.insert_one(message)
    print("Data has been stored in the database")

def deleteAllData():
    collection.delete_many({})
    print("All data in the database has been deleted")