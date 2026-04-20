from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGO_URI")
client = MongoClient(uri)

# TEST CONNECTION
try:
    client.admin.command('ping')
    print("Connected to MongoDB")
except Exception as e:
    print("MongoDB Error:", e)

db = client["cnbc_news"]

# Schema validation
validator = {
    "$jsonSchema": {
        "bsonType": "object",
        "required": ["url", "judul", "tanggal", "author", "kategori", "isi", "thumbnail"],
        "properties": {
            "url": {"bsonType": "string"},
            "judul": {"bsonType": "string"},
            "tanggal": {"bsonType": "string"},
            "author": {"bsonType": "string"},
            "kategori": {"bsonType": "string"},
            "isi": {"bsonType": "string"},
            "thumbnail": {"bsonType": "string"},
        }
    }
}

# Create collection (only once)
try:
    db.create_collection("berita", validator=validator)
except:
    pass

collection = db["berita"]