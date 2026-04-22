from pymongo import MongoClient

uri = "mongodb+srv://yaroslavlazurkevych_db_user:cOseZ0bz00I0569B@cluster0.bm8fqsf.mongodb.net/?appName=Cluster0"
client = MongoClient(uri)



# 1. Обробити список і записати ОКРЕМИМИ документами дані в MongoDB
# {
#     "title": "Position",
#     "company": "...",
#     "price": 4500,
# }

def storeData(data):
    try:
        database = client.get_database("sample_mflix")
        movies = database.get_collection("our_data")
        movies.insert_one(data)
    except Exception as e:
        raise Exception("Unable to insert the document: ", e)