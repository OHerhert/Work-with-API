import requests
import json

import pandas as pd
import matplotlib.pyplot as plt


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
# print(json.dumps(data_weather, indent=4))

params1 = {
    "latitude":50.4501,
    "longitude":30.5234,
    "hourly": "temperature_2m,wind_speed_10m"

}

data = requests.get(url=URL, params=params1)
data_kyiv = data.json()

# for i in range(5):
#     print(data_kyiv["hourly"]["time"][i], data_kyiv["hourly"]["temperature_2m"][i])

data_kyiv_cleaned = pd.DataFrame(data_kyiv["hourly"])
# temp_more_20  = data_kyiv_cleaned[data_kyiv_cleaned["temperature_2m"] > 20]
# temp_more_20.to_csv("temp_more_20.csv", index=False)

print(data_kyiv_cleaned.describe())

fig, aboba = plt.subplots()
aboba.plot(data_kyiv_cleaned["time"], data_kyiv_cleaned["temperature_2m"], marker= "o", color = "blue")
aboba.set_title("Показники температури")
aboba.set_xlabel("Час")
aboba.set_ylabel("Температура")
plt.show()

