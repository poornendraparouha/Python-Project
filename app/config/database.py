from pymongo import MongoClient
from app.config.settings import MONGO_URI, DATABASE_NAME

try: 
    client = MongoClient(MONGO_URI)
    client.admin.command("ping")
    print("MongoDB Connected Successfully")
    db = client[DATABASE_NAME]
except Exception as e:
    print(f"MongoDB Connection Failed: {e}")
