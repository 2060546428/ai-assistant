import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 34.76,
    "longitude": 113.65,
    "current": "temperature_2m,wind_speed_10m",
    "timezone": "Asia/Shanghai",
}

resp = requests.get(url, params=params, timeout=10)
data = resp.json()
current = data["current"]
print("郑州现在温度:", current["temperature_2m"], "度")
print("风速:", current["wind_speed_10m"], "km/h")