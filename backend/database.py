from pymongo import MongoClient
from backend.config import MONGO_URI,DB_NAME,USERS_COLLECTION


client=MongoClient(MONGO_URI)
db=client[DB_NAME]
users_col=db[USERS_COLLECTION]

