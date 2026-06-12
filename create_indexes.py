from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
uri = os.getenv("MONGO_URI")
client = MongoClient(uri)

db = client["wiki_pulse"]
collection = db["events"]

collection.create_index("timestamp")
collection.create_index("user")
collection.create_index("title")
collection.create_index(
    "event_id",
    unique=True
)

print("Indexes created successfully!")