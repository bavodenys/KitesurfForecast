import requests
import json
import os

WHAPI_TOKEN = os.getenv("WHAPI_TOKEN")
WHATSAPP_CHANNEL_ID = os.getenv("WHATSAPP_CHANNEL_ID")

url = "https://gate.whapi.cloud/messages/text"

headers = {
    "Authorization": f"Bearer {WHAPI_TOKEN}",
    "Content-Type": "application/json"
}

payload = {
    "to": WHATSAPP_CHANNEL_ID,
    "body": "Automatic kitesurf report to my channel"
}

try:
    response = requests.post(url, json=payload, headers=headers)
    print("Status:", response.status_code)

    # Mooi geformatteerde output
    try:
        print(json.dumps(response.json(), indent=4))
    except:
        print(response.text)

except Exception as e:
    print("Fout:", e)
