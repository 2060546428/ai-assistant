import requests
import json
API_KEY = "sk-388154e8a27c40ba8471c1aca225ed9f"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}
payload = {
    "model":"deepseek-chat",
    "messages":[
        {"role":"user","content":"用一百个字介绍一下STM32都能做什么"}],
        "stream":True,   
}
resp = requests.post(url, headers=headers, json=payload, timeout=60,stream=True)
for line in resp.iter_lines():
    if not line:
        continue
    text = line.decode("utf-8")
    if text == "data: [DONE]":
        break
    data = json.loads(text[6:])
    piece = data["choices"][0]["delta"].get("content","")
    print(piece,end="",flush=True)
print()