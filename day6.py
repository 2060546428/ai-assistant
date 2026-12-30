import requests
import json
from datetime import datetime

API_KEY = open("key.txt").read().strip()
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询某个城市的当前天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名，如郑州"},
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "查询当前日期和时间",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

question = input("你：")
messages = [{"role": "user", "content": question}]
payload = {"model": "deepseek-chat", "messages": messages, "tools": tools}
resp = requests.post(url, headers=headers, json=payload, timeout=30)
data = resp.json()
msg = data["choices"][0]["message"]

if not msg.get("tool_calls"):
    print("AI回答:", msg["content"])
else:
    call = msg["tool_calls"][0]
    name = call["function"]["name"]
    args = json.loads(call["function"]["arguments"])
    print("AI要调用:", name, "参数：", args)

    if name == "get_weather":
        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": 34.75, "longitude": 113.65, "current": "temperature_2m,wind_speed_10m"},
            timeout=30,
        ).json()
        temp = weather["current"]["temperature_2m"]
        wind = weather["current"]["wind_speed_10m"]
        result = f"{args['city']}当前温度{temp}度，风速{wind}km/h"
    elif name == "get_time":
        result = "现在是" + datetime.now().strftime("%Y年%m月%d日 %H:%M")
    print("工具结果:", result)

    messages.append(msg)
    messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    payload2 = {"model": "deepseek-chat", "messages": messages, "tools": tools}
    resp2 = requests.post(url, headers=headers, json=payload2, timeout=30)
    print("AI回答:", resp2.json()["choices"][0]["message"]["content"])