import requests
import json
URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude":50.91194,
    "longitude":34.80333,
    "current_weather": "true"
}

response = requests.get(url=URL, params=params)
if response.status_code == 200:
    print("Дані отримано")
else:
    print(f"Дані не отримано, код помилки {response.status_code}")

data_weather = response.json()
print(json.dumps(data_weather, indent=4))
