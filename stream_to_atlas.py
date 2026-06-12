from dotenv import load_dotenv
import os

import sys
import json
import requests

from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError

load_dotenv()

sys.stdout.reconfigure(encoding="utf-8")


uri = os.getenv("MONGO_URI")

client = MongoClient(uri)

db = client["wiki_pulse"]
collection = db["events"]

url = "https://stream.wikimedia.org/v2/stream/recentchange"

headers = {
    "User-Agent": "WikiPulse/1.0"
}

response = requests.get(
    url,
    headers=headers,
    stream=True
)

print(f"Connected to Wikimedia: {response.status_code}")

for line in response.iter_lines():

    if not line:
        continue

    decoded = line.decode(
        "utf-8",
        errors="ignore"
    )

    if not decoded.startswith("data:"):
        continue

    try:

        event = json.loads(
            decoded[5:].strip()
        )

        
        event_id = event.get("id")

        if event_id is None:
            continue

       
        document = {
            "event_id": event_id,
            "title": event.get("title", "Unknown"),
            "user": event.get("user", "Anonymous"),
            "bot": event.get("bot", False),
            "timestamp": event.get("timestamp"),
            "type": event.get("type", "unknown")
        }

        try:

            collection.insert_one(document)

            print(
                f"Saved: {document['title']}"
            )

        except DuplicateKeyError:

            print(
                f"Duplicate skipped: {event_id}"
            )

    except Exception as e:

        print(
            f"Processing Error: {e}"
        )