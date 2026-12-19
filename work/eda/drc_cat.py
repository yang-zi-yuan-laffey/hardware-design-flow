import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A4_drc.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
r=j.get("result",{})
print("passed",r.get("passed"))
for v in r.get("violations",[]): print(v.get("count"), v.get("title"))
