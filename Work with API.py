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


URL1 = "https://api.open-meteo.com/v1/forecast"
params1 = {
    "latitude":50.4501,
    "longitude":30.5234,
    "hourly": "temperature_2m,wind_speed_10m"

}

data = requests.get(url=URL1, params=params1)
data_kyiv = data.json()

for i in range(5):
    print(data_kyiv["hourly"]["time"][i], data_kyiv["hourly"]["temperature_2m"][i])