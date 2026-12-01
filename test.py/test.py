from pymongo import MongoClient
uri = "mongodb+srv://aryan22796_db_user:<db_password>@demo.04kv56y.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)