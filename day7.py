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
                "properties": {"city": {"type": "string", "description": "城市名，如郑州"}},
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

def call_model(messages):
    payload = {"model": "deepseek-chat", "messages": messages, "tools": tools}
    resp = requests.post(url, headers=headers, json=payload, timeout=30)
    return resp.json()["choices"][0]["message"]

def run_tool(name, args):
    if name == "get_weather":
        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": 34.75, "longitude": 113.65, "current": "temperature_2m,wind_speed_10m"},
            timeout=30,
        ).json()
        temp = weather["current"]["temperature_2m"]
        wind = weather["current"]["wind_speed_10m"]
        return f"{args['city']}当前温度{temp}度，风速{wind}km/h"
    elif name == "get_time":
        return "现在是" + datetime.now().strftime("%Y年%m月%d日 %H:%M")

messages = [{"role": "system", "content": "你是一个简洁的助手,回答不超过80字"}]
print("AI助手已启动,输入退出结束")
while True:
    question = input("你：")
    if question == "退出":
        break
    messages.append({"role": "user", "content": question})
    msg = call_model(messages)
    if msg.get("tool_calls"):
        call = msg["tool_calls"][0]
        args = json.loads(call["function"]["arguments"])
        result = run_tool(call["function"]["name"], args)
        messages.append(msg)
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
        msg = call_model(messages)
    messages.append({"role": "assistant", "content": msg["content"]})
    print("AI:", msg["content"])