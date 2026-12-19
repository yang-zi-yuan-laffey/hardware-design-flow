import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\silklist.json","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try:
        j=json.loads(raw.decode(enc)); break
    except Exception as e: pass
t=j["result"]["texts"]
des=[x for x in t if x.get("key")=="Designator"]
print("total",len(t),"designators",len(des))
for x in des[:30]:
    print(x["text"], "size", x.get("fontSize"), "vis", x.get("valueVisible"), "rot", x.get("rotation"), x.get("primitiveId"))
