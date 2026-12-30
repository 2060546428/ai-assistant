import requests
API_KEY = "sk-388154e8a27c40ba8471c1aca225ed9f"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}
messages = [

    {"role": "system", "content": "你是一个简洁的助手，回答不超过50字"},

]



while True:

    question = input("你：")

    if question == "退出":

        break

    messages.append({"role": "user", "content": question})

    payload = {"model": "deepseek-chat", "messages": messages}

    resp = requests.post(url, headers=headers, json=payload, timeout=30)

    reply = resp.json()["choices"][0]["message"]["content"]

    messages.append({"role": "assistant", "content": reply})

    print("AI:", reply)