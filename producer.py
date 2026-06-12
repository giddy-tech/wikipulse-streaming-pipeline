import json
import requests

url = "https://stream.wikimedia.org/v2/stream/recentchange"

headers = {
    "User-Agent": "WikiPulse/1.0"
}

response = requests.get(
    url,
    headers=headers,
    stream=True
)

print("Connected:", response.status_code)

for line in response.iter_lines():

    if not line:
        continue

    decoded = line.decode("utf-8", errors="ignore")

    if not decoded.startswith("data:"):
        continue

    try:

        event = json.loads(
            decoded[5:].strip()
        )

        title = event.get("title")

        if title:
            print(f"Page: {title}")

    except Exception:
        pass