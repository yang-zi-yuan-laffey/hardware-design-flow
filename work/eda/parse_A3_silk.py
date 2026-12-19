import json
raw=open(r"D:\大肥鱼工作区\circuit\work\eda\A3_silklist.txt","rb").read()
for enc in ("utf-16","utf-8-sig","utf-8"):
    try: j=json.loads(raw.decode(enc)); break
    except: pass
t=j["result"]["texts"]
des=[x for x in t if x.get("key")=="Designator"]
rot=[x for x in des if x.get("rotation") not in (0,None)]
print("rotated",len(rot),[x["text"] for x in rot])
open(r"D:\大肥鱼工作区\circuit\work\eda\A3_rot_ids.txt","w").write(",".join(x["primitiveId"] for x in rot))
