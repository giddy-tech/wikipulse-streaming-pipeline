from dotenv import load_dotenv
import os

import sys
from pymongo import MongoClient

load_dotenv()
sys.stdout.reconfigure(encoding="utf-8")

uri = os.getenv("MONGO_URI")

client = MongoClient(uri)

db = client["wiki_pulse"]
collection = db["events"]

print("\nTOP EDITED PAGES\n")

pipeline = [
    {
        "$group": {
            "_id": "$title",
            "edits": {"$sum": 1}
        }
    },
    {
        "$sort": {"edits": -1}
    },
    {
        "$limit": 10
    }
]

for doc in collection.aggregate(pipeline):
    print(
    str(doc).encode(
        "utf-8",
        errors="ignore"
    ).decode("utf-8")
)
    print("\nMOST ACTIVE USERS\n")

pipeline = [
    {
        "$group": {
            "_id": "$user",
            "edits": {"$sum": 1}
        }
    },
    {
        "$sort": {"edits": -1}
    },
    {
        "$limit": 10
    }
]

for doc in collection.aggregate(pipeline):
    print(doc)
    
    print("\nBOT VS HUMAN ACTIVITY\n")

pipeline = [
    {
        "$group": {
            "_id": "$bot",
            "count": {"$sum": 1}
        }
    }
]

for doc in collection.aggregate(pipeline):
    print(doc)