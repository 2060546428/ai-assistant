with open("test.txt","r",encoding="utf-8")as f:
    text = f.read()
    counter = {}
    for ch in text:
        if ch in "\n,。":
            continue
        counter[ch] = counter.get(ch,0) + 1
top5 = sorted(counter.items(),key=lambda x:x[1],reverse=True)[:5]
for ch,n in top5:
    print(ch,n)  