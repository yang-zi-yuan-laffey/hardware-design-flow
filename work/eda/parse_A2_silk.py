import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A2_silklist.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
t=j["result"]["texts"]
des=[x for x in t if x.get("key")=="Designator"]
rot=[x for x in des if x.get("rotation") not in (0,None)]
print("designators",len(des),"rotated",len(rot))
for x in rot: print(x["text"], x.get("rotation"), x["primitiveId"])
open(r"D:\大肥鱼工作区\circuit\work\eda\A2_rot_ids.txt","w").write(",".join(x["primitiveId"] for x in rot))
