import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A_list4.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
cs=j["result"]["components"]
print(len(cs))
for c in cs:
    if c["designator"].startswith("J"):
        print(json.dumps(c, ensure_ascii=False)[:600])
