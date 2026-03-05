import os
import requests

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID")

# Request wind data from 
# Request information about the tide
# Request weather information
# Request daylight

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 51.27,      # De Haan
        "longitude": 3.03,
        "hourly": "windspeed_10m,winddirection_10m,wave_height,wave_direction",
        "timezone": "Europe/Brussels"
    }
    r = requests.get(url, params=params)
    return r.json()



if __name__ == "__main__":

    result = get_weather()

    message = "Daily kitesurf forecast test from GitHub Actions!"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHANNEL_ID, "text": message}

    response = requests.post(url, json=payload)
    print("Status:", response.status_code)
    print("Response:", response.text)